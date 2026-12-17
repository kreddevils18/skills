# Smart App Banner reference

The banner is a meta tag in the page head. Safari on iOS and iPadOS reads it and draws a strip at the top of the page with the app's name, icon and a button. Nothing else renders it.

## Behavior

- The strip has a Close button. After the visitor closes it, it stays away on later visits to the site.
- App installed: the button says Open and starts the app.
- App not installed: the button opens the App Store page. Back on the website, a progress bar follows the download, then the button turns into Open.
- If the device cannot run the app or the app is not sold in the visitor's region, nothing shows.

## Tag

```html
<meta name="apple-itunes-app" content="app-id=123456789, app-argument=https://example.com/products/42">
```

| Parameter | Required | Value |
|---|---|---|
| `app-id` | yes | The numeric Apple ID of the app, digits only. |
| `app-argument` | no | A URL handed to the app when the visitor opens it from the banner. |

Parameters sit in one `content` string, separated by commas. A bare `app-id` is a complete tag.

What `app-argument` can carry:

- The page's own URL, so the app opens the matching screen.
- A URL with the visitor's search terms, so the search continues in the app.
- A URL with a session id, so the app picks up work begun on the site.

It only helps if the app already handles that URL. Without that, leave it off.

## Encoding

- A comma separates parameters, so percent-encode any comma inside the URL as `%2C`.
- When writing raw HTML, escape `&` in the URL as `&amp;`. Frameworks that build the tag from an object do this for you.
- Build `app-argument` on the server, from the request path or the item id. Use `encodeURIComponent` or the framework's equivalent on any value taken from the request.
- Keep the Apple ID in a single constant or public environment variable when more than one layout or page needs it.

## Snippets

Plain HTML:

```html
<head>
  <meta name="apple-itunes-app" content="app-id=123456789">
</head>
```

Next.js App Router, one id for the whole site, in the root layout:

```ts
import type { Metadata } from "next";

export const metadata: Metadata = {
  itunes: { appId: "123456789" },
};
```

Next.js App Router, per-page `app-argument` from a route param:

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

Next.js Pages Router: write the plain meta tag inside `next/head`.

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

Any other server template: print the same `<meta>` in the head and build `app-argument` from the request URL.

## What breaks it

- A browser other than Safari on iOS or iPadOS, or any desktop browser.
- The page loaded inside a frame.
- The iOS Simulator, which never draws the banner. Test on a real device.
- A banner the visitor closed on an earlier visit.
- An app not sold in the visitor's region or not supported on their device.
- A missing tag in the server HTML, a tag outside the head, a second tag on the same page, or an `app-id` that is not numeric.

## Check

```bash
curl -s https://example.com/page | grep -io '<meta name="apple-itunes-app"[^>]*>'
```

Expect one match on each page that should carry the banner, with a numeric id and a valid URL if `app-argument` is set. Expect none on the others. A passing grep does not prove the banner displays: confirm in Safari on a real iPhone.
