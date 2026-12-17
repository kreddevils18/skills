### Screenshots

**You own the story and the specs. Delegate image production, review every frame.** Covers screenshots, videos and the Play feature graphic. Run per store and device class.

1. **Read the inputs.** `aso/context.md` and the media rules in `references/store-rules.md`.
2. **Study the bar** (**the-store-is-the-spec**): first three screenshots, icon and rating of the top results for the head keyword in the target storefront. Copy nothing.
3. **Write the story before any image** (**win-the-first-screen**). Frame 1 says what the app is and why to want it; frames 2 and 3 give the next two benefits. One sentence of user gain per frame.
4. **Use real app UI** from the device class, with used-looking data. Show no missing feature, future screen or competitor logo (**play-by-store-rules**). Write captions per `references/writing.md`, with no price, ranking or award claim, and run `python3 <aso-mode>/scripts/lint_prose.py` on them.
5. **Delegate production** to a `builder` agent or the user's design tool. Folder: `aso/screenshots/<store>/<device>/<locale>/`, files `01-...`, `02-...` in display order.
6. **Check each device** with `python3 <aso-mode>/scripts/screenshots.py --store <store> --device <device> <folder>`. App Store: `iphone-6.1`, `iphone-6.9`, `iphone-6.5`, `ipad-13`. Play: `phone`, `tablet-7`, `tablet-10`, `feature-graphic`. Fix every error; fix or justify each warning.
7. **Feature graphic and video.** Graphic: one 1024 by 500 image, no transparency, readable small, app name and one benefit. Video: main job in the first seconds, in the app, sound off. Confirm specs in the consoles first.
8. **Localize** per `playbooks/localization.md`, re-render, check the longest string fits. Dark variants only if the app has dark mode.
9. **Review against the story.** One message per frame, first three in order, no cut-off text, nothing the app lacks. Send failures back naming frames.
10. **Baseline** conversion and impressions by source, country and dates (**measure-with-the-lag**). A split test goes through `playbooks/conversion-test.md` (**test-one-variable**).
11. **Hand folders to `playbooks/ship.md`.** Uploading the set or submitting a version that carries it waits for the user. Done means the live page shows the frames, with a labelled screenshot (**verify-on-the-live-listing**).

**Reply:** story with captions, `scripts/screenshots.py` result per device, video and graphic status, baseline, folders written, spend.
