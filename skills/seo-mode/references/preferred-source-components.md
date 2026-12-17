# Preferred source button: component examples

Used by `playbooks/preferred-source.md`. Adapt names and locations to the project and reuse its button primitive and tokens.

## The URL, defined once

```ts
export const SITE_URL = "https://example.com";

export const GOOGLE_PREFERRED_SOURCE_URL =
  "https://www.google.com/preferences/source?q=" +
  encodeURIComponent(new URL(SITE_URL).host);
```

## Next.js / React server component

```tsx
import { GOOGLE_PREFERRED_SOURCE_URL } from "@/lib/site";

type Props = { variant?: "default" | "compact"; className?: string };

export function PreferredSourceButton({ variant = "default", className }: Props) {
  return (
    <a
      href={GOOGLE_PREFERRED_SOURCE_URL}
      target="_blank"
      rel="noopener"
      className={["inline-flex min-h-11 max-w-full items-center gap-2 rounded-md border px-4 py-2", className]
        .filter(Boolean).join(" ")}
    >
      <GoogleIcon aria-hidden="true" className="size-5 shrink-0" />
      <span className="flex flex-col">
        <span>Prefer us on Google</span>
        {variant === "default" && <span>See more of our stories in Google Search.</span>}
      </span>
      <span className="sr-only">(opens in a new tab)</span>
    </a>
  );
}
```

No `"use client"`: no state or effects. `GoogleIcon` is the site's own icon component. Place `<PreferredSourceButton />` at the end of articles and `variant="compact"` in the footer.

## Test

```tsx
it("links to Google's source preferences for the site host", () => {
  render(<PreferredSourceButton />);
  const link = screen.getByRole("link", {
    name: /prefer us on google.*\(opens in a new tab\)/i,
  });
  expect(link).toHaveAttribute(
    "href",
    "https://www.google.com/preferences/source?q=example.com",
  );
  expect(link).toHaveAttribute("target", "_blank");
  expect(link.getAttribute("rel")).toContain("noopener");
});
```

Assert the literal URL, not the imported constant, so the test catches a wrong host.
