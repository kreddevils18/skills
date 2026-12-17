# sameAs profile catalog

The profiles a product is expected to have, in the order to create them. Used by `playbooks/entity.md`. Signup URLs and platform rules drift: open the URL and follow what the page shows now.

## Pick the set

| Product type | Core set (create all) | Add when the product has it |
|---|---|---|
| Consumer app (B2C, iOS/Android) | X, Instagram, Threads, TikTok, YouTube, Pinterest, Bluesky | App Store, Google Play, AlternativeTo, Facebook Page |
| B2B SaaS, developer or AI tool | X, LinkedIn company page, Bluesky, YouTube | GitHub organization, Crunchbase, F6S, G2, Capterra, StackShare, SaaSHub, AlternativeTo |
| Company with several products | Company: X, LinkedIn company page, GitHub organization | Each product: its own socials only if it posts separately; its store pages always |

A core profile that is missing is work to do, not a verdict. The right column is optional: record a row there only when the page exists or the user asks, and offer the optional ones once in the approval message.

## Who owns the account

Two emails are involved, and only one is ever public.

- Login: the founder's personal account or email, so one person keeps every product's pages in one place. It is never shown on a profile and never written into the repository.
- Public contact: the brand's role address (`hello@` or `support@` on the domain) in any contact field. Personal phone numbers and home addresses never go in a public field.

Each platform is one of two models. Confirm on the signup page, because the rules change.

- Shared: one personal login owns many brand pages. Sign in as the founder and create the brand page under that account.
- Per brand: each account needs its own email. Use a plus alias of the founder's email (`name+<handle>@...`) when the provider supports it, else the brand role address. Record which one in `seo/sameas-profiles.json` without writing the address.

## Tier 1: brand socials

| Platform | Signup | Account model | Link back to the site | Notes |
|---|---|---|---|---|
| X | `https://x.com/i/flow/signup` | Per brand (plus alias) | Profile "Website" field | Brand handle, not the founder's account |
| Instagram | Logged in as the founder: Accounts Center, "Add account", "Create new account" | Shared through Accounts Center | Bio link after switching to a Professional account | Threads is created from this account |
| Threads | `https://www.threads.net/` (log in with the brand's Instagram) | Follows Instagram | Profile link field | Same handle as Instagram |
| TikTok | `https://www.tiktok.com/signup` | Per brand (plus alias) | Website field needs a Business account | Switch to Business in settings to unlock the link |
| YouTube | Logged in as the founder: `https://www.youtube.com/account`, "Create a channel" with a custom name | Shared: one Google account holds many brand channels | Channel "Links" section | A brand channel, not the personal one |
| Pinterest | Logged in as the founder: "Add account", create a linked business account | Shared, up to the platform's limit | Claim the website (meta tag or DNS) | The claimed site is a strong link back |
| Bluesky | `https://bsky.app/` | Per brand (personal email if accepted, else plus alias) | Set the handle to the domain (DNS TXT `_atproto`) | A domain handle proves ownership by itself |
| Facebook Page | `https://www.facebook.com/pages/create` | Shared: the founder's profile admins every Page | Page "Website" field | The Page, never the personal profile, goes in sameAs |
| LinkedIn company page | `https://www.linkedin.com/company/setup/new/` | Shared: the founder's profile admins every page | Page "Website" field | |

## Tier 2: company and developer profiles

| Platform | Create | Account model | Notes |
|---|---|---|---|
| GitHub organization | `https://github.com/account/organizations/new` | Shared: the founder's account owns every org | Verify the domain in org settings |
| Crunchbase | `https://www.crunchbase.com/add-new` | Shared | Goes through review; `pending` until approved |
| F6S | `https://www.f6s.com/` (create a company profile) | Shared | |

## Tier 3: listings

| Page | Created by | Entity level |
|---|---|---|
| App Store, Google Play | The app's store release, not a signup | App node |
| AlternativeTo, SaaSHub, StackShare, G2, Capterra, GetApp, Software Advice | The Links playbook (`playbooks/links.md`, directory submissions section), from the founder's one vendor or user account per site | App or product node (Organization for a single-product brand) |

Record these in `seo/sameas-profiles.json` with status `pending` while in review, so the next run rechecks them.

## Brand facts

Profiles ask for the same facts, so keep them in one place: the `brand` block of `seo/sameas-profiles.json`. Take the name, URL and description from the site's own JSON-LD and metadata, and ask the user only for what the site does not show.

- Handle: one handle everywhere, checked on every platform before the first signup. If it is taken somewhere, use one fallback everywhere.
- Display name: exactly the site's JSON-LD `name`.
- Bio: from the site's description, cut to each limit. No emojis or hype words.
- Link: the site URL.
- Public contact email: the brand role address.

```json
{
  "brand": {
    "name": "Example App",
    "url": "https://example.com",
    "handle": "exampleapp",
    "handle_fallback": null,
    "bio_80c": "Short bio for Instagram and TikTok (<=80c)",
    "bio_150c": "Bio for X, Threads, Bluesky, Pinterest (<=150c)",
    "public_contact_email": "hello@example.com",
    "avatar_1024": "https://example.com/brand/avatar-1024.png",
    "cover_x_1500x500": "https://example.com/brand/cover-x-1500x500.png",
    "cover_youtube_2560x1440": "https://example.com/brand/cover-youtube-2560x1440.png",
    "cover_linkedin_1128x191": "https://example.com/brand/cover-linkedin-1128x191.png",
    "cover_facebook_1640x624": "https://example.com/brand/cover-facebook-1640x624.png"
  }
}
```

## Assets: ready before the first signup

A profile with a default avatar or an empty header looks abandoned, and filling it later is the step that gets skipped. Confirm current sizes on each platform's help page.

| Asset | Size | Used by |
|---|---|---|
| Square avatar (logo on a solid background, safe inside a circle crop) | 1024x1024 PNG | Every platform |
| X header | 1500x500 | X |
| YouTube banner (text inside the 1546x423 center safe area) | 2560x1440 | YouTube |
| LinkedIn cover | 1128x191 | LinkedIn company page |
| Facebook cover | 1640x624 | Facebook Page |
| Bluesky banner | 3000x1000 | Bluesky |
| Screenshots, OG image | the site's own | Pinterest first pins, YouTube trailer thumbnail, listings |

Build covers from the site's own visuals (hero, screenshots, brand colors) and commit them under the site's public brand folder so the URLs above resolve.

## `seo/sameas-profiles.json`

A working file next to the `brand` block. Keep it out of commits (add it to `.gitignore`): the site never reads it, and the attempt log would add commit noise and publish how the accounts were set up. Read it before every run and update it after every step. The official list itself lives in the site memory, and each live URL in the proof store.

```json
{
  "entity": { "name": "Example App", "type": "consumer-app", "site": "https://example.com" },
  "profiles": [
    {
      "platform": "Instagram",
      "tier": 1,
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
          "notes": "Handle available; account created, email code sent"
        }
      ]
    }
  ]
}
```

`login` says which account owns the profile (`founder account (shared)`, `plus alias +<handle>` or `brand role address`), never the address itself.

`status` is one of:

- `unknown`: the handle is not checked conclusively yet.
- `missing`: not created.
- `creating`: signup started, waiting on the user for a code or approval.
- `pending`: created but in review or not public yet.
- `live`: passes every check in step 10 of `playbooks/entity.md`, goes into code.
- `skipped`: the user declined it, with the reason in `next`.
- `skipped_paid`: the next step needs a payment the user has not approved.

`attempts` is append-only: one receipt per step tried (`signup`, `verify_email`, `fill_profile`, `business_mode`, `check_public`) with the time, result (`done`, `waiting_on_user`, `failed`, `skipped_paid`), the page URL, the images attached in `media` and a one-line note. A rerun reads it first, skips every step already `done` and resumes at the first one that is not.
