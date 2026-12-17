### Smart App Banner

**You own the tag and its check. The user owns the app's App Store listing, the deploy and the device test.**

1. **Decide whether it fits.** It shows only in Safari on iPhone and iPad, when the app runs on the device and is sold in the visitor's region. No iOS audience or app not live: stop. Syntax: `references/smart-app-banner.md`.
2. **Get the numeric app id** from App Store Connect (Apple ID under App Information) or the digits after `id` in the App Store URL. Never guess or reuse one. If neither is in reach, ask and stop.
3. **Choose the pages.** Home, an app landing page, content matching the app. Not checkout, legal or unrelated pages. Keep the id in one constant or public env var (**smallest-change**).
4. **Add `app-argument` only** when the iOS app already handles that URL. If unknown, leave it out and tell the user what it would enable.
5. **Render the tag** in server HTML, once per page, inside the head (find it via `package.json`). A `builder` agent applies the snippet on a branch. If the banner may not show, work through "What breaks it" in the reference.
6. **Prove it** (**prove-it-works**). Run the reference's curl check on the production URL: exactly one match with a numeric id on each chosen page, none elsewhere. Then screenshot the page in Safari on a real iPhone, labelled with URL and date. With no device, mark it pending: curl alone does not show the banner.
7. **Ship** through `playbooks/ship.md`. The deploy waits for the user.
8. **Log it** in `aso/context.md`: pages, whether `app-argument` was set, date, device check done or pending.

**Reply:** fit, app id source, pages chosen, whether `app-argument` was added, curl result, device check done or pending, the deploy pause, spend (none).
