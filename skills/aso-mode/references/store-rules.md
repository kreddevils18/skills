# Store rules

Seen 2026-12-17 on official pages. "(not confirmed, check in App Store Connect / Play Console)" means no official page said it: not a rule, and no script result stands in for it. Re-read the source before a submission near a limit. "New version" ships with an app version and review. "Anytime" needs none. Counts are characters unless stated.

## App Store: text fields

| Field | Limit | Indexed | Change needs | Notes |
|---|---|---|---|---|
| App name | 30, at least 2 | yes | Until submitted to App Review, then a new version or an editable status | See 2.3.7 |
| Subtitle | 30 | yes | New version (not confirmed, check in App Store Connect). Footnote 4 of App information: some fields can be entered anytime but go to review with the next version | See 2.3.7 |
| Keyword field | 100 bytes, each keyword over two characters | yes | New version (which statuses allow an edit: not confirmed, check in App Store Connect) | Platform page says bytes, search page characters: count bytes for non-Latin locales. Comma separated, no spaces after commas |
| Promotional text | 170 | no | Anytime | No ranking effect, no keywords |
| Description | 4000, plain text, no HTML | no (not on Apple's ranking list) | New version (not confirmed, check in App Store Connect) | |
| What's New | 4000 | no (not on Apple's ranking list) | New version. Not shown on a first version, required on later ones | 2.3.12 |
| App Review notes | 4000 bytes | no | New version | Not public |
| Primary and secondary category | one each | yes | Per Apple's category rules, confirm in App Store Connect | Wrong categories can get a rejection |

Sources:
- https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
- https://developer.apple.com/help/app-store-connect/reference/app-information/app-information
- https://developer.apple.com/app-store/search/
- https://developer.apple.com/help/app-store-connect/reference/app-information/required-localizable-and-editable-properties

Apple's search page: title, subtitle, keywords, primary and secondary category are indexed; downloads, ratings and reviews count. Keyword field: no words from the name, subtitle or category, no plurals of included words, no generic terms like "app" or "game".

## App Store: media

Media is not indexed. Default page changes need a new version; custom product pages and product page optimization treatments need none but go through review.

| Asset | Limit | Notes |
|---|---|---|
| Screenshots | 1 to 10 per device size, `.jpeg`, `.jpg` or `.png`, no alpha | 2.3.3 |
| iPhone 6.9 in | 1260 x 2736, 1290 x 2796, 1320 x 2868, or landscape swaps | Optional. Else scaled 6.5 in screenshots are used |
| iPhone 6.5 in | 1284 x 2778, 1242 x 2688, or swaps | Required if the app runs on iPhone and no 6.9 in set is given |
| iPhone 6.1 in | 1179 x 2556, 1206 x 2622, or swaps | Apple's page lists it as the required iPhone size. With a consistent UI, the highest required resolution is scaled down for the rest |
| iPad 13 in | 2064 x 2752, 2048 x 2732, or swaps | Required if the app runs on iPad |
| App preview video | up to 3 per localization and device size, 15 to 30 seconds, 500 MB, H.264 (`.mov`, `.m4v`, `.mp4`) or ProRes 422 HQ (`.mov`), 30 fps at most | Poster frame defaults to 5 seconds in. Shown before screenshots. 2.3.4. Processing up to 24 hours |

Sources:
- https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications

Screenshots become required for apps built with the iOS 27.1 SDK from April 2027. Other device sizes are on the screenshot page.

## App Store: custom pages, tests, events, ratings

- Custom product pages: up to 70 per app. Each varies screenshots, app previews, promotional text and keywords, plus an optional deep link on iOS 18 and iPadOS 18 or later. No new app version. Page, metadata and edits need App Review approval. A page's keywords make it show for those searches instead of the default page. https://developer.apple.com/app-store/custom-product-pages/ and https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions
- CPP keywords: from the latest approved app version, per localization, each keyword combination unique to one page, no maximum stated. Indexed once the page is approved and visible. Same two pages, and https://developer.apple.com/app-store/search/
- Product page optimization: up to 3 treatments against the original: icon, screenshots, app previews. Runs 90 days or until stopped. Not indexed. New metadata needs App Review approval. Alternate icons need every icon variant in the binary, other tests no new version. https://developer.apple.com/app-store/product-page-optimization/
- In-app event: name 30, short description 50, long description 120, internal reference name 64 (unique). Indexed: not stated (not confirmed, check in App Store Connect). Approved before users see it. Up to 10 published at once, 15 approved per app, 15 minutes to 31 days long, published at most 14 days before start. https://developer.apple.com/help/app-store-connect/offer-in-app-events/offer-in-app-events
- Rating prompt: at most 3 times in 365 days if the person has not rated this app on the device. If they have, only for a new app version after more than 365 days. Not indexed. Code change. Never call it from a button tap. Does nothing in TestFlight, always shows in development builds. https://developer.apple.com/documentation/storekit/skstorereviewcontroller/requestreview(in:)
- Reset summary rating: checkbox on a version, resets the rating on release. Not indexed. Version must be submitted and released. Cannot be undone, hits all storefronts, written reviews stay. Role Admin or App Manager, iOS, macOS and tvOS, one platform at a time for universal apps. https://developer.apple.com/help/app-store-connect/monitor-ratings-and-reviews/reset-an-app-summary-rating

## App Store: App Review rules for metadata

| Guideline | Rule |
|---|---|
| 2.3.1 | Notes for Review describe new features and changes specifically. No features or services the app lacks, no false price |
| 2.3.2 | Descriptions and screenshots show which featured items need an extra purchase |
| 2.3.3 | Screenshots show the app in use. Title art, login pages and splash screens alone do not count. Overlays allowed |
| 2.3.4 | Previews are video captures of the app. Narration and overlays allowed |
| 2.3.7 | Unique name, accurate keywords. No trademarked terms, popular app names, pricing information or irrelevant phrases to game search. Names 30 characters at most. Names, subtitles, screenshots and previews carry no prices, terms or descriptions that belong to another metadata type. Subtitles: no references to other apps, no unverifiable product claims. Apple may change keywords it finds inappropriate |
| 2.3.8 | Icons, screenshots and previews fit a 4+ rating. "For Kids" and "For Children" are reserved for the Kids Category |
| 2.3.9 | You hold the rights to everything shown. Use fictional account data |
| 2.3.10 | No names, icons or imagery of other mobile platforms or alternative marketplaces |
| 2.3.12 | Describe significant changes in What's New. Bug fix and performance updates can use a generic line |

Source: https://developer.apple.com/app-store/review/guidelines/#2.3.7

2.3.7 does not name celebrities or competitors. A competitor name falls under "trademarked terms", "popular app names" and the subtitle ban on references to other apps: a rejection risk in any field. A celebrity name is a likely 2.3.1 or rights problem, not a written Apple rule.

## Google Play: text fields

No new app release; listing edits go through review in the Publishing overview.

| Field | Limit | Indexed | Notes |
|---|---|---|---|
| Title | 30 | yes in practice (Google does not publish the field list, not confirmed, check in Play Console) | One per language. Full-width and half-width characters both count |
| Short description | 80 | yes in practice (not confirmed) | No emoji, emoticons, special characters, line breaks or capitals for emphasis. No ranking or promo words ("Best", "#1", "Top", "New", "Discount", "Sale"), calls to action ("download now") or keywords added only for search |
| Full description | 4000 | yes in practice (not confirmed) | Everyday language, not a keyword list. Repetitive or unrelated keywords can violate policy |
| Developer name | no limit seen | not stated | Title rules on emoji, caps, ranking |

Sources:
- https://support.google.com/googleplay/android-developer/answer/9859152
- https://support.google.com/googleplay/android-developer/answer/9866151
- https://support.google.com/googleplay/android-developer/answer/13393723
- https://support.google.com/googleplay/android-developer/answer/9859654

Google does not list which fields feed search (ratings, reviews, downloads also count). Mark a keyword plan that treats title, short and full description as indexed as an assumption.

## Google Play: graphics and video

Changes go through review. Sources: the first two Play pages above.

| Asset | Limit | Notes |
|---|---|---|
| App icon | 512 x 512, 32-bit PNG with alpha, at most 1024 KB | No badges or text implying rank, price or Play categories |
| Feature graphic | 1024 x 500, JPEG or 24-bit PNG, no alpha. Required. File size cap not stated (not confirmed, check in Play Console) | No rank, award, testimonial or price words, calls to action or store badges. Keep key content out of the cutoff zones |
| Phone screenshots | 2 to 8. JPEG or 24-bit PNG, no alpha. Each side 320 to 3840 px. Long side at most 2.3 times the short side. Up to 8 MB each | A tagline overlay covers at most 20 percent of the image. Show the real app |
| Tablet and Chromebook screenshots | at least 4 recommended, each side 1080 to 7680 px | 16:9 landscape or 9:16 portrait |
| Foldable screenshots | 3 to 8, each side 960 to 3840 px, up to 8 MB | Optional |
| Promo video | YouTube video URL in the preview video field. Not a playlist or channel. No timecode parameters. Public or unlisted, embeddable, not age restricted, monetization off | Optional, recommended for games. First 30 seconds autoplay |
| Image alt text | 140 characters | Do not start with "photo of" or "image of" |

A 1080 px phone short side is not a rule on these pages, so `scripts/screenshots.py` skips it. 1080 px applies to tablet and Chromebook screenshots.

## Google Play: custom listings, experiments, promotional content

- Custom store listings: up to 50. Changes name, icon, descriptions, graphics. Contact details, privacy policy and category stay shared. Targeting: country, pre-registration, search keywords, ads traffic, user states (lapsed, churned, buyers). One listing per country, each with a unique URL parameter. Not auto-translated. Ads-targeted listings need approval before they show. https://support.google.com/googleplay/android-developer/answer/9867158
- Store listing experiments: one default graphics experiment (icon, feature graphic, screenshots) or up to five localized experiments (also descriptions) at a time. Up to 2 variants against the current listing. Stops after 6 months. Test one attribute at a time. https://support.google.com/googleplay/android-developer/answer/6227309
- Promotional content: offers, time-limited events, major updates. Submit at most 60 days before the start, at least 4 days before for review, at least 14 days before when featuring is requested. Runs up to four weeks. Needs tagline, description, text-free primary image, square image. Cannot be edited after submission. Image sizes and text limits: separate guidelines page (not confirmed, check in Play Console). https://support.google.com/googleplay/android-developer/answer/12932541

## Google Play: metadata policy

Source: https://support.google.com/googleplay/android-developer/answer/9898842

- Title (30 characters or less), icon, developer name: no emoji, emoticons or repeated special characters; no ALL CAPS unless brand name; no ranking or performance claims ("#1", "Popular"), price or promotion ("10% off", "free for limited time only"), or Play programs ("Editor's choice", "New").
- Icon: no misleading symbols (a fake message dot, a download symbol on an unrelated app).
- Title, description: no ranking-manipulating keywords or special characters, no repetitive or unrelated keywords, no "best game ever" claims.
- Description: no unattributed or anonymous testimonials. All metadata: no celebrity name or brand logo without permission.
- Graphics: show the real app. Keep "Best", "#1", "Free" and "Million Downloads" out of the feature graphic, screenshots and video (https://support.google.com/googleplay/android-developer/answer/9866151).

## Which script enforces which rule

`scripts/metadata.py` takes a listing JSON:

| Rule | Check |
|---|---|
| Length: App Store name 30, subtitle 30, promotional text 170, description 4000, What's New 4000 characters; keyword field 100 bytes (UTF-8). Play title 30, short description 80, full description 4000 | error per field |
| Keyword field: space next to a comma, empty term, duplicate term, term of two characters or fewer, word whose singular or plural is already in the field, name or subtitle | warning |
| Keyword field repeats a word from the name or subtitle | warning (one-word-one-slot) |
| Keyword field holds `app`, `apps`, `game`, `games` (Apple: avoid generic terms) | warning |
| Keyword field holds `iphone`, `ipad`, `free` (common practice, not an Apple rule) | warning |
| Subtitle repeats a word from the name | warning |
| Competitor name in any field | error |
| App Store name or subtitle holds `free`, `sale`, `discount`, `% off`, `$`, `€`, `£` (pricing, 2.3.7) | warning |
| App Store name or subtitle holds `best` or `#1` (not named in 2.3.7; treated as an unverifiable claim) | warning |
| Play title or short description holds an emoji, or an ALL CAPS word that is not a brand term | error in title, warning in short |
| Play title or short description holds a term the metadata policy names: `#1`, `number one`, `app of the year`, `best of play`, `popular`, `editor's choice`, `new`, `% off`, `cash back`, `free for a limited time` | error in title, warning in short |
| Play title or short description holds a word only Google's guidance names: `best`, `top`, `free`, `sale`, `discount`, `million downloads` | warning in both |
| Play full description repeats a non-stopword more than `--max-repeats` times | warning (stuffing) |

`scripts/keyword_field.py` packs terms into the 100 byte field. It drops words already in the name or subtitle, stopwords, duplicates, words of two characters or fewer and plurals of kept, name or subtitle words, and stops at the byte limit.

`scripts/screenshots.py`:

| Rule | Check |
|---|---|
| App Store 1 to 10 screenshots per device size | count error |
| App Store sizes for 6.1 in, 6.9 in, 6.5 in and 13 in iPad | size error |
| Mixed orientations in one set | warning |
| Play phone 2 to 8, tablets 0 to 8 | count error |
| Play phone each side 320 to 3840 px, long side at most 2.3 times the short side | error |
| Play tablet each side 320 to 7680 px | error |
| Play tablet side under 1080 px (recommended minimum) | warning |
| Alpha channel (App Store and Play) | error |
| Play file over 8 MB | error |
| Play feature graphic exactly 1024 x 500, no alpha | error |

## Rules no script checks

- Plurals beyond a trailing `s` or `es`.
- App preview length (15 to 30 seconds), size (500 MB), codec, frame rate.
- 2.3.7 claims: unverifiable subtitle claims, references to other apps in the subtitle, trademarked terms that are not a listed competitor, irrelevant phrases.
- Guidelines 2.3.1 to 2.3.4 and 2.3.8 to 2.3.12.
- Whether a field is editable without a new version: read the status in App Store Connect.
- Custom product page, custom store listing, in-app event and promotional content rules: counts, keyword uniqueness across pages, dates, image rules.
- Play icon (512 x 512, 32-bit PNG, 1024 KB), image alt text (140 characters), tagline share of a screenshot (20 percent), video settings, store badges in graphics.
- Play metadata policy beyond the listed checks: misleading icon symbols, unattributed testimonials, celebrity names and logos, keywords a repeat count misses, short description calls to action ("download now", "try now").
- Rating prompt frequency and the reset-rating choice.

## Values not confirmed

- App Store subtitle, keyword field, description, What's New: whether each changes without a new version.
- App Store in-app events: whether event text is indexed.
- App Store custom product page promotional text and name limits.
- Play feature graphic file size cap.
- Play promotional content image sizes and text limits.
- Which Play fields feed store search.
