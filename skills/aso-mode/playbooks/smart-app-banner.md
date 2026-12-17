### Smart App Banner

**You own the tag and its check. The user owns the app's App Store listing, the deploy and the device test.**

1. Decide whether it fits. The banner is Apple's own strip at the top of a page in Safari on iPhone and iPad. It shows only when the app can run on the device and is sold in the visitor's region. Other browsers, desktop and frames ignore it. If the website has no iOS audience or the app is not live on the App Store, say so and stop. Syntax and snippets are in `references/smart-app-banner.md`.
2. Get the numeric app id from App Store Connect (the app's Apple ID under App Information) or from the App Store URL, the digits after `id`. Never guess it and never reuse an id from another project. If neither source is in reach, ask the user and stop there.
3. Find where the head is rendered: the layout or head file of the website's framework, from `package.json` and the project tree. Read the site repo before choosing the snippet.
4. Choose the pages. Put the tag only on pages where promoting the app helps the visitor: the home page, an app landing page, content that matches what the app does. Not on checkout, legal pages or pages about something else. Ask when it is unclear. Keep the id in one constant or public env var when several pages share it (**smallest-change**).
5. Decide on `app-argument`. Add it only when the iOS app already handles that URL, through universal links or custom URL handling. If unknown, leave it out and tell the user what it would enable. Making the app handle the URL is an app code change, outside this playbook.
6. Render the tag in the server HTML, once per page, inside the head. Static or server-rendered output works. A tag injected by client JavaScript after load is not reliable. Have a `builder` agent apply the matching snippet from the reference on a branch.
7. If the banner may not show, work through the causes in order: a browser other than Safari on iOS, an iframe, the iOS Simulator (it never shows the banner), a banner the visitor already closed, an app not sold in their region or not supported on their device, a tag that is missing from the server HTML, outside the head, duplicated or carrying a non-numeric id.
8. Prove it (**prove-it-works**). On the production URL, grep the server HTML:
   ```bash
   curl -s https://example.com/page | grep -io '<meta name="apple-itunes-app"[^>]*>'
   ```
   Expect exactly one match on each chosen page with a numeric id, and none on pages that should stay clean. Then open the page in Safari on a real iPhone and take a screenshot labelled with the URL and the date. With no device in reach, mark that step pending and say the curl check alone does not show the banner appears.
9. Ship through `playbooks/ship.md`. The deploy waits for the user.
10. Log it in `aso/context.md`: the pages, whether `app-argument` was set, the date, and the device check as done or pending.

**Reply:** whether it fits, the app id source, the pages chosen, whether `app-argument` was added, the curl result, the device check as done or pending, the pause on deploy, spend (none).
