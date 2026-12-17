# Smart App Banner reference

A meta tag in the page head. Safari on iOS and iPadOS draws the strip: Open if installed, else the App Store page. A closed banner stays away. Nothing shows if the device cannot run the app or it is not sold in the visitor's region.

## Tag

```html
<meta name="apple-itunes-app" content="app-id=123456789, app-argument=https://example.com/products/42">
```

- `app-id`: required, digits only.
- `app-argument`: optional URL handed to the app on open. Only helps if the app handles it.

One comma separated `content` string. A bare `app-id` is complete.

## Encoding

- Comma inside the URL: `%2C`.
- Raw HTML: escape `&` as `&amp;`.
- Build `app-argument` on the server, with `encodeURIComponent` on request values.

## Snippets

Plain HTML:

```html
<head>
  <meta name="apple-itunes-app" content="app-id=123456789">
</head>
```

Next.js App Router, root layout:

```ts
import type { Metadata } from "next";

export const metadata: Metadata = {
  itunes: { appId: "123456789" },
};
```

Next.js App Router, per-page `app-argument`:

```ts
import type { Metadata } from "next";

export async function generateMetadata(
  { params }: { params: Promise<{ id: string }> },
): Promise<Metadata> {
  const { id } = await params;
  return {
    itunes: {
      appId: "123456789",
      appArgument: `https://example.com/products/${encodeURIComponent(id)}`,
    },
  };
}
```

Next.js Pages Router, `next/head`:

```tsx
import Head from "next/head";

export default function Page() {
  return (
    <>
      <Head>
        <meta name="apple-itunes-app" content="app-id=123456789" />
      </Head>
    </>
  );
}
```

Nuxt:

```ts
useHead({
  meta: [{ name: "apple-itunes-app", content: "app-id=123456789" }],
});
```

Astro:

```astro
---
const argument = Astro.url.href;
---
<head>
  <meta name="apple-itunes-app" content={`app-id=123456789, app-argument=${argument}`} />
</head>
```

Other templates: print the same `<meta>` in the head.

## What breaks it

- A browser other than Safari on iOS or iPadOS.
- The page inside a frame.
- The iOS Simulator, which never draws it. Use a real device.
- A banner the visitor closed earlier.
- An app not sold in the visitor's region or unsupported on the device.
- No tag in the server HTML, a tag outside the head, a second tag, or a non-numeric `app-id`.

## Check

```bash
curl -s https://example.com/page | grep -io '<meta name="apple-itunes-app"[^>]*>'
```

Expect one match, with a numeric id, on each page that should carry the banner, none elsewhere. A match does not prove it displays: confirm on a real iPhone.
