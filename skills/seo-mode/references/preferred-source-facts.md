# Preferred sources: facts

Used by `playbooks/preferred-source.md`. Source: Google Search Central, "Preferred sources", https://developers.google.com/search/docs/appearance/preferred-sources (checked 2026-11-17). Re-read it if anything below looks out of date.

- Readers pick sources at `https://www.google.com/preferences/source`, which has a search box. Owners check that the site is listed by searching for it there.
- For a reader who picked the site: Top Stories shows it more often with a "preferred" label. AI Mode and AI Overviews can show it with the label.
- Eligible: domain and subdomain sites only (`https://www.example.com/`, `https://code.example.com/`). Subdirectories (`https://www.example.com/blog`) do not qualify.
- For AI Mode and AI Overviews the site must be included in Search generative AI features in Search Console. That is the owner's setting.
- Google offers three ways to promote it. None is required.
  1. JavaScript button: `publisher.js` from `news.google.com` plus a `google-add-preferred-source-btn` element with `data-theme` and `data-lang`. Google's recommended option.
  2. Advanced JavaScript (`publisher.mjs` or a manual callback queue) for custom triggers.
  3. Deeplink when JavaScript is not possible: `https://www.google.com/preferences/source?q=example.com`. Works in newsletters and social posts too.
- Optional translated badge graphics: `https://services.google.com/fh/files/helpcenter/google_preferred_source_badge_all_languages.zip`.

## Why the playbook uses the deeplink

No third-party script, no request to Google before a click, no `data-theme` that ignores a live theme toggle, and it works without JS. It gives up Google's automatic label translation and return-to-page. Translate the label with the site's own i18n. The new tab keeps the article open.

## Host rules

- Use the canonical host the site declares (metadata base URL, sitemap, canonical tags), without scheme, path or trailing slash. Usually the bare domain; `www.` or a subdomain only if that is the canonical host.
- URL-encode the value (`encodeURIComponent`).
- A site that is only a subpath of a larger domain is not eligible. Tell the user instead of adding a button.
