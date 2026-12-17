import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "screenshots.py")
MB8 = 8 * 1024 * 1024


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def chunk(kind, data=b""):
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def png_bytes(width, height, color_type=2, trns=False):
    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0))
    if color_type == 3:
        out += chunk(b"PLTE", b"\x00\x00\x00")
    if trns:
        out += chunk(b"tRNS", b"\x00")
    return out + chunk(b"IEND")


def jpeg_bytes(width, height):
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    sof0 = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, height, width, 1) + b"\x01\x11\x00"
    return b"\xff\xd8" + app0 + sof0 + b"\xff\xd9"


class Shots(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def write(self, name, data, size=None):
        path = os.path.join(self.dir, name)
        with open(path, "wb") as f:
            f.write(data)
            if size and size > len(data):
                f.seek(size - 1)
                f.write(b"\0")
        return path

    def png(self, name, width, height, size=None, **kw):
        return self.write(name, png_bytes(width, height, **kw), size)

    def jpg(self, name, width, height):
        return self.write(name, jpeg_bytes(width, height))

    def check(self, store, device, *paths):
        out = run("--store", store, "--device", device, "--json", *paths)
        self.assertIn(out.returncode, (0, 1), out.stderr)
        data = json.loads(out.stdout)
        return out.returncode, data

    def messages(self, data, severity=None):
        return [r["message"] for r in data["results"] if severity is None or r["severity"] == severity]


class AppStore(Shots):
    def test_each_accepted_size_passes_for_its_device(self):
        accepted = {
            "iphone-6.9": [(1260, 2736), (1290, 2796), (1320, 2868)],
            "iphone-6.5": [(1242, 2688), (1284, 2778)],
            "iphone-6.1": [(1179, 2556), (1206, 2622)],
            "ipad-13": [(2064, 2752), (2048, 2732)],
        }
        for device, sizes in accepted.items():
            for width, height in sizes:
                for w, h in ((width, height), (height, width)):
                    path = self.png(f"{device}-{w}x{h}.png", w, h)
                    code, data = self.check("app_store", device, path)
                    self.assertEqual(code, 0, (device, w, h, data))
                    self.assertEqual(data["summary"]["errors"], 0)

    def test_size_from_another_device_fails(self):
        path = self.png("a.png", 1242, 2688)
        code, data = self.check("app_store", "iphone-6.9", path)
        self.assertEqual(code, 1)
        self.assertTrue(any("not accepted for iphone-6.9" in m for m in self.messages(data, "error")))

    def test_arbitrary_wrong_size_fails(self):
        code, data = self.check("app_store", "ipad-13", self.png("a.png", 1000, 1000))
        self.assertEqual(code, 1)
        self.assertEqual(data["summary"]["errors"], 1)

    def test_ten_screenshots_pass_and_eleven_fail(self):
        paths = [self.png(f"s{i:02d}.png", 1290, 2796) for i in range(11)]
        code, _ = self.check("app_store", "iphone-6.9", *paths[:10])
        self.assertEqual(code, 0)
        code, data = self.check("app_store", "iphone-6.9", *paths)
        self.assertEqual(code, 1)
        self.assertTrue(any("1 to 10" in m for m in self.messages(data, "error")))

    def test_zero_screenshots_fail(self):
        empty = tempfile.mkdtemp()
        code, data = self.check("app_store", "iphone-6.9", empty)
        self.assertEqual(code, 1)
        self.assertTrue(any("0 files" in m for m in self.messages(data, "error")))

    def test_mixed_orientation_warns_and_exits_zero(self):
        a = self.png("a.png", 1290, 2796)
        b = self.png("b.png", 2796, 1290)
        code, data = self.check("app_store", "iphone-6.9", a, b)
        self.assertEqual(code, 0)
        self.assertEqual(data["summary"]["warnings"], 1)
        self.assertTrue(any("mixed" in m for m in self.messages(data, "warn")))

    def test_same_orientation_does_not_warn(self):
        a = self.png("a.png", 1290, 2796)
        b = self.png("b.png", 1320, 2868)
        _, data = self.check("app_store", "iphone-6.9", a, b)
        self.assertEqual(data["summary"]["warnings"], 0)

    def test_alpha_png_fails_on_app_store(self):
        for kw in ({"color_type": 6}, {"color_type": 4}, {"color_type": 2, "trns": True}):
            path = self.png("a.png", 1290, 2796, **kw)
            code, data = self.check("app_store", "iphone-6.9", path)
            self.assertEqual(code, 1, kw)
            self.assertTrue(any("alpha" in m for m in self.messages(data, "error")), kw)

    def test_opaque_png_passes_on_app_store(self):
        code, _ = self.check("app_store", "iphone-6.9", self.png("a.png", 1290, 2796, color_type=2))
        self.assertEqual(code, 0)

    def test_iphone_6_1_rejects_other_iphone_sizes(self):
        code, _ = self.check("app_store", "iphone-6.1", self.png("a.png", 1290, 2796))
        self.assertEqual(code, 1)

    def test_jpeg_dimensions_are_read(self):
        path = self.jpg("a.jpg", 1290, 2796)
        code, data = self.check("app_store", "iphone-6.9", path)
        self.assertEqual(code, 0)
        row = data["results"][0]
        self.assertEqual((row["width"], row["height"]), (1290, 2796))


class GooglePlay(Shots):
    def phone_set(self, *sizes):
        return [self.png(f"p{i}.png", w, h) for i, (w, h) in enumerate(sizes)]

    def test_phone_with_one_file_fails_and_two_pass(self):
        one = self.phone_set((1080, 1920))
        code, data = self.check("google_play", "phone", *one)
        self.assertEqual(code, 1)
        self.assertTrue(any("2 to 8" in m for m in self.messages(data, "error")))
        two = self.phone_set((1080, 1920), (1080, 1920))
        code, data = self.check("google_play", "phone", *two)
        self.assertEqual((code, data["summary"]["errors"]), (0, 0))

    def test_phone_with_nine_files_fails(self):
        paths = self.phone_set(*[(1080, 1920)] * 9)
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)
        self.assertTrue(any("9 files" in m for m in self.messages(data, "error")))

    def test_phone_with_eight_files_passes(self):
        paths = self.phone_set(*[(1080, 1920)] * 8)
        code, _ = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 0)

    def test_tablets_accept_zero_and_one_file(self):
        empty = tempfile.mkdtemp()
        for device in ("tablet-7", "tablet-10"):
            code, _ = self.check("google_play", device, empty)
            self.assertEqual(code, 0, device)
            code, _ = self.check("google_play", device, self.png(f"{device}.png", 1200, 1920))
            self.assertEqual(code, 0, device)

    def test_tablet_with_nine_files_fails(self):
        paths = [self.png(f"t{i}.png", 1200, 1920) for i in range(9)]
        code, _ = self.check("google_play", "tablet-10", *paths)
        self.assertEqual(code, 1)

    def test_side_over_3840_fails_and_3840_passes(self):
        ok = self.phone_set((1920, 3840), (1920, 3840))
        code, _ = self.check("google_play", "phone", *ok)
        self.assertEqual(code, 0)
        bad = self.phone_set((1920, 3841), (1920, 3840))
        code, data = self.check("google_play", "phone", *bad)
        self.assertEqual(code, 1)
        self.assertTrue(any("320 to 3840" in m for m in self.messages(data, "error")))

    def test_side_under_320_fails(self):
        paths = self.phone_set((319, 600), (1080, 1920))
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)
        self.assertTrue(any("320 to 3840" in m for m in self.messages(data, "error")))

    def test_ratio_over_2_3_fails_and_2_3_passes(self):
        at = self.phone_set((1080, 2484), (1080, 1920))
        code, _ = self.check("google_play", "phone", *at)
        self.assertEqual(code, 0)
        over = self.phone_set((1080, 2500), (1080, 1920))
        code, data = self.check("google_play", "phone", *over)
        self.assertEqual(code, 1)
        self.assertTrue(any("2.3" in m for m in self.messages(data, "error")))

    def test_ratio_applies_to_landscape_too(self):
        paths = self.phone_set((2500, 1080), (1920, 1080))
        code, _ = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)

    def test_png_with_alpha_color_type_6_fails(self):
        paths = [self.png("a.png", 1080, 1920, color_type=6), self.png("b.png", 1080, 1920)]
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)
        self.assertTrue(any("alpha" in m for m in self.messages(data, "error")))

    def test_png_with_gray_alpha_color_type_4_fails(self):
        paths = [self.png("a.png", 1080, 1920, color_type=4), self.png("b.png", 1080, 1920)]
        code, _ = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)

    def test_png_with_trns_chunk_fails(self):
        paths = [self.png("a.png", 1080, 1920, color_type=2, trns=True), self.png("b.png", 1080, 1920)]
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)
        self.assertTrue(any("alpha" in m for m in self.messages(data, "error")))

    def test_indexed_png_with_trns_chunk_fails(self):
        paths = [self.png("a.png", 1080, 1920, color_type=3, trns=True), self.png("b.png", 1080, 1920)]
        code, _ = self.check("google_play", "phone", *paths)
        self.assertEqual(code, 1)

    def test_opaque_png_and_jpeg_pass(self):
        paths = [self.png("a.png", 1080, 1920, color_type=2), self.jpg("b.jpg", 1080, 1920)]
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual((code, data["summary"]["errors"]), (0, 0))

    def test_file_over_8mb_fails_and_exactly_8mb_passes(self):
        small = self.png("a.png", 1080, 1920)
        exact = self.png("b.png", 1080, 1920, size=MB8)
        code, _ = self.check("google_play", "phone", small, exact)
        self.assertEqual(code, 0)
        big = self.png("c.png", 1080, 1920, size=MB8 + 1)
        code, data = self.check("google_play", "phone", small, big)
        self.assertEqual(code, 1)
        self.assertTrue(any("8 MB" in m for m in self.messages(data, "error")))

    def test_phone_short_side_under_1080_does_not_warn(self):
        paths = self.phone_set((1000, 1800), (1000, 1800))
        code, data = self.check("google_play", "phone", *paths)
        self.assertEqual((code, data["summary"]), (0, {"files": 2, "errors": 0, "warnings": 0}))

    def test_tablet_side_under_1080_warns_and_exits_zero(self):
        for device in ("tablet-7", "tablet-10"):
            code, data = self.check("google_play", device, self.png(f"{device}.png", 800, 1280))
            self.assertEqual((code, data["summary"]["errors"], data["summary"]["warnings"]), (0, 0, 1), device)
            self.assertTrue(any("1080" in m and "recommended tablet minimum" in m for m in self.messages(data, "warn")))

    def test_tablet_sides_of_1080_and_up_do_not_warn(self):
        for device in ("tablet-7", "tablet-10"):
            code, data = self.check("google_play", device, self.png(f"{device}.png", 1080, 1920))
            self.assertEqual((code, data["summary"]["warnings"]), (0, 0), device)

    def test_tablet_allows_sides_up_to_7680(self):
        for device in ("tablet-7", "tablet-10"):
            code, data = self.check("google_play", device, self.png(f"{device}.png", 3840, 7680))
            self.assertEqual((code, data["summary"]["errors"]), (0, 0), device)

    def test_tablet_side_over_7680_fails(self):
        for device in ("tablet-7", "tablet-10"):
            code, data = self.check("google_play", device, self.png(f"{device}.png", 3841, 7681))
            self.assertEqual(code, 1, device)
            self.assertTrue(any("320 to 7680" in m for m in self.messages(data, "error")))

    def test_tablet_side_under_320_fails_without_the_warning(self):
        code, data = self.check("google_play", "tablet-10", self.png("t.png", 319, 600))
        self.assertEqual(code, 1)
        self.assertTrue(any("320 to 7680" in m for m in self.messages(data, "error")))
        self.assertEqual(data["summary"]["warnings"], 0)

    def test_phone_limit_stays_3840(self):
        code, data = self.check("google_play", "phone", *self.phone_set((1920, 3841), (1920, 3840)))
        self.assertEqual(code, 1)
        self.assertTrue(any("320 to 3840" in m for m in self.messages(data, "error")))


class FeatureGraphic(Shots):
    def test_1024x500_passes(self):
        code, data = self.check("google_play", "feature-graphic", self.png("f.png", 1024, 500))
        self.assertEqual((code, data["summary"]["errors"]), (0, 0))

    def test_jpeg_1024x500_passes(self):
        code, _ = self.check("google_play", "feature-graphic", self.jpg("f.jpg", 1024, 500))
        self.assertEqual(code, 0)

    def test_any_other_size_fails(self):
        for w, h in ((1024, 501), (1023, 500), (500, 1024), (2048, 1000)):
            code, data = self.check("google_play", "feature-graphic", self.png(f"f{w}x{h}.png", w, h))
            self.assertEqual(code, 1, (w, h))
            self.assertTrue(any("1024x500" in m for m in self.messages(data, "error")))

    def test_two_files_fail(self):
        a = self.png("a.png", 1024, 500)
        b = self.png("b.png", 1024, 500)
        code, data = self.check("google_play", "feature-graphic", a, b)
        self.assertEqual(code, 1)
        self.assertTrue(any("exactly one" in m for m in self.messages(data, "error")))

    def test_no_files_fail(self):
        code, _ = self.check("google_play", "feature-graphic", tempfile.mkdtemp())
        self.assertEqual(code, 1)

    def test_alpha_fails(self):
        code, data = self.check("google_play", "feature-graphic", self.png("f.png", 1024, 500, color_type=6))
        self.assertEqual(code, 1)
        self.assertTrue(any("alpha" in m for m in self.messages(data, "error")))

    def test_over_8mb_fails_and_points_to_play_console(self):
        code, data = self.check("google_play", "feature-graphic", self.png("f.png", 1024, 500, size=MB8 + 1))
        self.assertEqual(code, 1)
        self.assertTrue(any("Play Console" in m for m in self.messages(data, "error")))


class Inputs(Shots):
    def test_directory_picks_only_image_files_sorted_by_name(self):
        folder = tempfile.mkdtemp()
        for name, data in (("b.png", png_bytes(1290, 2796)), ("a.jpg", jpeg_bytes(1290, 2796)), ("c.JPEG", jpeg_bytes(1290, 2796)),
                           ("notes.txt", b"hello"), ("d.gif", b"GIF89a"), ("e.webp", b"RIFF")):
            with open(os.path.join(folder, name), "wb") as f:
                f.write(data)
        os.mkdir(os.path.join(folder, "nested.png"))
        code, data = self.check("app_store", "iphone-6.9", folder)
        self.assertEqual(code, 0)
        files = [os.path.basename(r["file"]) for r in data["results"]]
        self.assertEqual(files, ["a.jpg", "b.png", "c.JPEG"])
        self.assertEqual(data["summary"]["files"], 3)

    def test_directory_does_not_recurse(self):
        folder = tempfile.mkdtemp()
        os.mkdir(os.path.join(folder, "sub"))
        with open(os.path.join(folder, "sub", "a.png"), "wb") as f:
            f.write(png_bytes(1290, 2796))
        code, data = self.check("app_store", "iphone-6.9", folder)
        self.assertEqual(code, 1)
        self.assertEqual(data["summary"]["files"], 0)

    def test_file_and_directory_arguments_combine(self):
        folder = tempfile.mkdtemp()
        with open(os.path.join(folder, "a.png"), "wb") as f:
            f.write(png_bytes(1290, 2796))
        single = self.png("b.png", 1290, 2796)
        _, data = self.check("app_store", "iphone-6.9", folder, single)
        self.assertEqual(data["summary"]["files"], 2)

    def test_unknown_format_is_an_error_row(self):
        text = self.write("shot.png", b"not an image at all")
        good = self.png("good.png", 1290, 2796)
        code, data = self.check("app_store", "iphone-6.9", text, good)
        self.assertEqual(code, 1)
        row = next(r for r in data["results"] if r["file"] == text)
        self.assertEqual(row["severity"], "error")
        self.assertIsNone(row["width"])
        self.assertIn("unknown image format", row["message"])

    def test_gif_given_as_a_file_is_an_error_row(self):
        gif = self.write("a.gif", b"GIF89a\x01\x00\x01\x00")
        code, data = self.check("google_play", "tablet-7", gif)
        self.assertEqual(code, 1)
        self.assertEqual(data["results"][0]["severity"], "error")

    def test_truncated_png_is_an_error_row(self):
        path = self.write("a.png", b"\x89PNG\r\n\x1a\n")
        code, data = self.check("app_store", "iphone-6.9", path)
        self.assertEqual(code, 1)
        self.assertTrue(any(r["file"] == path and r["severity"] == "error" for r in data["results"]))

    def test_jpeg_without_frame_header_is_an_error_row(self):
        path = self.write("a.jpg", b"\xff\xd8\xff\xe0\x00\x04\x00\x00\xff\xd9")
        code, data = self.check("app_store", "iphone-6.9", path)
        self.assertEqual(code, 1)
        self.assertTrue(any(r["file"] == path and r["severity"] == "error" for r in data["results"]))

    def test_jpeg_progressive_and_lossless_frame_markers_are_read(self):
        for marker in (b"\xff\xc1", b"\xff\xc2", b"\xff\xc3", b"\xff\xc5", b"\xff\xcf"):
            sof = marker + struct.pack(">HBHHB", 11, 8, 2796, 1290, 1) + b"\x01\x11\x00"
            path = self.write("m.jpg", b"\xff\xd8" + sof + b"\xff\xd9")
            code, data = self.check("app_store", "iphone-6.9", path)
            self.assertEqual(code, 0, marker)
            self.assertEqual((data["results"][0]["width"], data["results"][0]["height"]), (1290, 2796))

    def test_jpeg_dht_marker_is_not_a_frame_header(self):
        dht = b"\xff\xc4" + struct.pack(">H", 4) + b"\x00\x00"
        sof = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, 2796, 1290, 1) + b"\x01\x11\x00"
        path = self.write("m.jpg", b"\xff\xd8" + dht + sof + b"\xff\xd9")
        _, data = self.check("app_store", "iphone-6.9", path)
        self.assertEqual((data["results"][0]["width"], data["results"][0]["height"]), (1290, 2796))

    def test_bad_input_exits_two(self):
        good = self.png("a.png", 1290, 2796)
        cases = [
            ["--store", "app_store", "--device", "iphone-6.9", os.path.join(self.dir, "missing.png")],
            ["--store", "app_store", "--device", "phone", good],
            ["--store", "google_play", "--device", "iphone-6.9", good],
            ["--store", "app_store", "--device", "nope", good],
            ["--store", "nope", "--device", "phone", good],
            ["--store", "app_store", "--device", "iphone-6.9"],
            ["--device", "iphone-6.9", good],
        ]
        for args in cases:
            self.assertEqual(run(*args).returncode, 2, args)


class Output(Shots):
    def test_json_shape(self):
        paths = [self.png("a.png", 1290, 2796), self.png("b.png", 1000, 1000)]
        code, data = self.check("app_store", "iphone-6.9", *paths)
        self.assertEqual(code, 1)
        self.assertEqual(set(data), {"store", "device", "summary", "results"})
        self.assertEqual((data["store"], data["device"]), ("app_store", "iphone-6.9"))
        self.assertEqual(data["summary"], {"files": 2, "errors": 1, "warnings": 0})
        for row in data["results"]:
            self.assertEqual(set(row), {"severity", "file", "width", "height", "message"})
            self.assertIn(row["severity"], {"error", "warn", "ok"})
        ok = next(r for r in data["results"] if r["file"] == paths[0])
        self.assertEqual((ok["severity"], ok["width"], ok["height"], ok["message"]), ("ok", 1290, 2796, "ok"))

    def test_table_has_header_ok_row_and_summary(self):
        paths = [self.png("a.png", 1290, 2796), self.png("b.png", 1000, 1000)]
        out = run("--store", "app_store", "--device", "iphone-6.9", *paths)
        self.assertEqual(out.returncode, 1)
        lines = out.stdout.splitlines()
        self.assertEqual(lines[0], "| severity | file | width x height | message |")
        self.assertTrue(any(l.startswith("| ok |") and "1290x2796" in l for l in lines))
        self.assertTrue(any(l.startswith("| error |") and "1000x1000" in l for l in lines))
        self.assertEqual(lines[-1], "2 files, 1 error(s), 0 warning(s)")

    def test_set_level_rows_have_no_dimensions(self):
        out = run("--store", "google_play", "--device", "phone", self.png("a.png", 1080, 1920))
        self.assertEqual(out.returncode, 1)
        self.assertTrue(any(l.startswith("| error | (set) | - |") for l in out.stdout.splitlines()))

    def test_errors_sort_before_warnings_before_ok(self):
        paths = [self.png("a.png", 1080, 1920), self.png("b.png", 1000, 1800), self.png("c.png", 1080, 1920, color_type=6)]
        _, data = self.check("google_play", "phone", *paths)
        order = [r["severity"] for r in data["results"]]
        self.assertEqual(order, sorted(order, key=["error", "warn", "ok"].index))


if __name__ == "__main__":
    unittest.main()
