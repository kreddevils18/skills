### Entity profiles

**You own the list of official profiles and the proof it is live. The user owns every login, every verification code and every deploy.**

1. Goal: one entity Google and AI answers can join across the web. Read the site memory (`references/context.md`) for profiles already listed.
2. Decide which node each `sameAs` belongs to (a wrong merge tells Google different things are one).
   - Single-product brand: brand socials and the product's listings go in `Organization.sameAs`. Store pages go in the app node when the graph has one.
   - Several products: only the company's own profiles go in `Organization.sameAs`. Each product's store page, socials and listings go in its own node, linked by `publisher`.
   - A founder's or employee's account goes on a `founder` `Person` node, never in the brand's list.
   - When unclear which entity a page is about, pick the reading that merges nothing and say so.
3. Build the set. Read the JSON-LD source and the current list. Pick the core set from `references/sameas-profiles.md` and write each status to `$SEO_DATA/sameas-profiles.json`. Give handle and brand searches to a `scout` agent at $0 (free web search). Check each handle in the browser logged out: `curl` gets a login wall from Instagram, TikTok, Threads and X. An unconfirmed handle is `unknown`. Recheck every `pending` and `creating` entry. Show the set as a table (platform, status, URL or next step) before creating anything.
4. Make the brand facts and images before any signup. Images and the Bluesky DNS record are site changes: a `builder` agent ships them through step 12.
5. **Pause for the user's yes.** One message for the batch: platforms, handle, login per platform, bio, images, optional extras once, and the email plus aliases build on (used only in signup forms, never written to a file). A declined profile becomes `skipped` with the reason.
6. Drive each approved signup in the user's real browser (computer use for a desktop-only signup). With neither, hand the user the signup URL, handle, bio and image files and take the profile URL back. The user types every password, verification code, phone number and CAPTCHA, or approves it in their password manager. Set `creating`, say what the page waits for, and ask for the code when it is sent. Never type a password.
7. Form rules on every signup and profile page:
   - Never fill a hidden field (`type="hidden"`, `display:none`, `aria-hidden="true"`, `tabindex="-1"`) or one labelled as a trap (`_honeypot`, `bot-field`, "Leave this empty").
   - Open an embedded form (Typeform, Tally, an iframe) at its own URL in a new tab.
   - Upload images yourself. When the "Upload" button opens the system picker (Bluesky), patch `HTMLInputElement.prototype.click` and `EventTarget.prototype.dispatchEvent` to keep the `<input type="file">`, press the button, then upload to that input.
   - Accept terms and cookie banners at the minimum. Spend nothing: X Premium, Meta Verified and LinkedIn Premium Page are never needed. A step needing payment becomes `skipped_paid` (**price-before-you-pull**).
8. Fill the profile from the brand facts: name, bio, site link, avatar, cover, business mode when the link needs it. Open it logged out: public, brand name, site link, brand avatar not the default. Set `live`, or `pending` with reason and recheck date. Append a receipt to `attempts` after every step.
9. Review sites and directories go through `playbooks/links.md` (directory submissions). Track them `pending` here until step 10 passes.
10. Judge each candidate page on the live URL now. It goes in only when all hold:
    - it is live (no 404, "pending review" or login) at its canonical URL;
    - it is about this entity only, under the same name, and links back to the site;
    - its name, one-line description, logo and founder match the brand facts from step 4 word for word;
    - the account behind it belongs to the user and is verified.
    Always exclude the pages in `references/sameas-candidate-pages.md`. Give each page a verdict with one line of reason, and say what would make an excluded one eligible.
11. Record the result (**smallest-change**). The official list goes in the site memory, merged into a section. Each `live` URL is a fact in the proof store (`references/proof.md`). Add a dated research log line.
12. Through a `builder` agent, edit the single source list the JSON-LD reads and run the project's JSON-LD test. Ship through `playbooks/ship.md`. A merge into the deploying branch waits for the user and for the PR's checks. No tag or GitHub Release unless the user announced a version.
13. **Verify on the production page** (**verify-on-the-live-url**, **prove-it-works**). Run `curl -s https://<domain> | grep -o '"sameAs":\[[^]]*\]'`, count the links and compare with the shipped list. Screenshot `https://validator.schema.org/` run on the live URL, never a mock. The validator nesting `Organization` under the product's `publisher` for an `@id` reference is expected.
14. Close only when every core profile is `live` and shipped, or has a status with a next step and date. If CI, the deploy or the validator could not run, say so: that is not a pass.

**Reply:** the profile table with status and next step, each candidate's verdict, the live link count with the `curl` output and the validator screenshot, the proof files written, what waits on the user, spend.
