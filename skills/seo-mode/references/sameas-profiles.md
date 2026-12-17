# sameAs profile catalog

Used by `playbooks/entity.md`. Signup URLs and rules drift: open the URL and follow what the page shows now.

## Pick the set

| Product type | Core set (create all) | Add when the product has it |
|---|---|---|
| Consumer app | X, Instagram, Threads, TikTok, YouTube, Pinterest, Bluesky | App Store, Google Play, AlternativeTo, Facebook Page |
| B2B SaaS, developer or AI tool | X, LinkedIn company page, Bluesky, YouTube | GitHub organization, Crunchbase, F6S, G2, Capterra, StackShare, SaaSHub, AlternativeTo |
| Company with several products | Company: X, LinkedIn company page, GitHub organization | Each product: its own socials only if it posts separately; its store pages always |

## Who owns the account

- Login: the founder's account or email. Never shown on a profile or written to the repo.
- Public contact: the brand role address (`hello@` or `support@`). No personal phone or home address.
- Shared platforms: sign in as the founder and create the brand page under that account.
- Per brand platforms: use a plus alias of the founder's email (`name+<handle>@...`), else the role address. Record which in `$SEO_DATA/sameas-profiles.json`, never the address.


## Platforms

| Platform | Signup | Model | Link back to the site |
|---|---|---|---|
| X | `https://x.com/i/flow/signup` | Per brand | Profile "Website" field |
| Instagram | Founder logged in: Accounts Center, "Add account" | Shared | Bio link, after switching to Professional |
| Threads | `https://www.threads.net/` with the brand's Instagram | Follows Instagram | Profile link field |
| TikTok | `https://www.tiktok.com/signup` | Per brand | Website field needs a Business account |
| YouTube | Founder logged in: `https://www.youtube.com/account`, "Create a channel" with a custom name | Shared | Channel "Links" section |
| Pinterest | Founder logged in: "Add account", linked business account | Shared | Claim the website (meta tag or DNS) |
| Bluesky | `https://bsky.app/` | Per brand | Handle set to the domain (DNS TXT `_atproto`) |
| Facebook Page | `https://www.facebook.com/pages/create` | Shared | Page "Website" field. The Page, never the personal profile, goes in sameAs |
| LinkedIn company page | `https://www.linkedin.com/company/setup/new/` | Shared | Page "Website" field |
| GitHub organization | `https://github.com/account/organizations/new` | Shared | Verify the domain in org settings |
| Crunchbase | `https://www.crunchbase.com/add-new` | Shared | Review applies: `pending` until approved |
| F6S | `https://www.f6s.com/` | Shared | Company profile |

App Store and Google Play pages come from the app's store release (app node). AlternativeTo, SaaSHub, StackShare, G2, Capterra, GetApp and Software Advice come from `playbooks/links.md` (directory submissions), from one vendor account per site. Record them as `pending` while in review.

## Brand facts

Keep them in the `brand` block of `$SEO_DATA/sameas-profiles.json`, taken from the site's JSON-LD and metadata. Ask the user only for what the site does not show.

- Handle: one everywhere, checked on every platform before the first signup. If taken, use one fallback everywhere.
- Display name: exactly the JSON-LD `name`.
- Bio: from the site description, cut to each limit. No emojis.

```json
{
  "brand": {
    "name": "Example App",
    "url": "https://example.com",
    "handle": "exampleapp",
    "handle_fallback": null,
    "bio_80c": "Instagram and TikTok bio",
    "bio_150c": "X, Threads, Bluesky, Pinterest bio",
    "public_contact_email": "hello@example.com",
    "avatar_1024": "https://example.com/brand/avatar-1024.png"
  }
}
```

## Assets, ready before the first signup

Confirm sizes on each platform's help page. Add a `cover_<platform>_<WxH>` URL per cover to `brand`.

| Asset | Size |
|---|---|
| Square avatar, logo on a solid background, safe in a circle crop | 1024x1024 PNG |
| X header | 1500x500 |
| YouTube banner (text inside the 1546x423 center) | 2560x1440 |
| LinkedIn cover | 1128x191 |
| Facebook cover | 1640x624 |
| Bluesky banner | 3000x1000 |

Build covers from the site's visuals and commit them under its public brand folder.

## `$SEO_DATA/sameas-profiles.json`

Add it to `.gitignore`. Read it before every run, update it after every step. The official list lives in the site memory, each live URL in the proof store.

```json
{
  "entity": { "name": "Example App", "type": "consumer-app", "site": "https://example.com" },
  "profiles": [
    {
      "platform": "Instagram",
      "node": "Organization",
      "status": "creating",
      "login": "founder account (shared)",
      "url": null,
      "checkedAt": "2026-12-04",
      "next": "User enters the email code, then switch to Professional and add the site link",
      "attempts": [
        {
          "at": "2026-12-04T11:02:00+07:00",
          "step": "signup",
          "result": "waiting_on_user",
          "url": "https://www.instagram.com/accounts/emailsignup/",
          "media": [],
          "notes": "Handle available; email code sent"
        }
      ]
    }
  ]
}
```

`login` is `founder account (shared)`, `plus alias +<handle>` or `brand role address`.

`status`:

- `unknown`: handle not checked conclusively.
- `missing`: not created.
- `creating`: signup started, waiting on the user.
- `pending`: created, in review or not public.
- `live`: passes every check in step 10 of `playbooks/entity.md`; goes into code.
- `skipped`: the user declined, reason in `next`.
- `skipped_paid`: the next step needs a payment the user has not approved.

`attempts` is append-only, one receipt per step (`signup`, `verify_email`, `fill_profile`, `business_mode`, `check_public`) with result `done`, `waiting_on_user`, `failed` or `skipped_paid`. A rerun skips every `done` step and resumes at the first that is not.
