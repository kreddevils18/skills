# Store rules

Every listing field with its limit, whether the store indexes it for search, and what a change needs. Numbers were read from the official pages on 2026-12-17. A value marked "(not confirmed, check in App Store Connect / Play Console)" was not on an official page: do not treat it as a rule, and do not let a script result stand in for it. Stores move these numbers, so re-read the source before a submission that sits close to a limit.

"New version" means the change ships with an app version and its review. "Anytime" means it can change without a new version. Counting is in characters unless a cell says bytes.

## App Store: text fields

| Field | Limit | Indexed for search | Change needs | Notes |
|---|---|---|---|---|
| App name | 30 characters, at least 2 | yes | Editable until the app is submitted to App Review. After that, a new version or a version status that allows editing. | No prices, no terms unrelated to the name (guideline 2.3.7). |
| Subtitle | 30 characters | yes | New version (not confirmed, check in App Store Connect). App information footnote 4 says some fields can be entered anytime but go to review with the next version submission. | Must not reference other apps or make unverifiable claims (2.3.7). |
| Keyword field | 100 bytes, each keyword longer than two characters | yes | New version (set on the version, not confirmed which statuses allow an edit, check in App Store Connect). | The platform page says bytes, the search page says characters. They differ for non-Latin scripts: count bytes when the locale is not Latin. Comma separated, no spaces after commas. |
| Promotional text | 170 characters | no | Anytime, no new submission. | Apple states it does not affect search ranking and should not carry keywords. |
| Description | 4000 characters, plain text | no (not on Apple's list of ranking inputs) | New version (not confirmed, check in App Store Connect). | HTML is not supported. |
| What's New | 4000 characters | no (not on Apple's list of ranking inputs) | New version. Not shown on a first version, required on later ones. | Significant changes must be described (2.3.12). |
| App Review notes | 4000 bytes | no | New version | Not public. |
| Primary and secondary category | one each | yes | Per Apple's category rules, confirm in App Store Connect. | Wrong categories are grounds for rejection. |

Sources, seen 2026-12-17:
- https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
- https://developer.apple.com/help/app-store-connect/reference/app-information/app-information
- https://developer.apple.com/app-store/search/
- https://developer.apple.com/help/app-store-connect/reference/app-information/required-localizable-and-editable-properties

Apple's search page lists title, subtitle, keywords and primary category as the text relevance inputs, adds that the secondary category is indexed, and says user behavior (downloads, ratings, reviews) also counts. It tells you not to repeat words from the name, subtitle or category in the keyword field, to avoid plurals of words already included, and to avoid generic terms like "app" or "game".

## App Store: media

| Asset | Limit | Indexed | Change needs | Notes |
|---|---|---|---|---|
| Screenshots | 1 to 10 per device size, `.jpeg`, `.jpg` or `.png`, no alpha or transparency | no | New version for the default page. Custom product pages and product page optimization treatments change without a new version but go through review. | Show the app in use (2.3.3). |
| iPhone 6.9 in (Dynamic Island, large) | 1260 x 2736, 1290 x 2796, 1320 x 2868, or the landscape swaps | no | as above | Optional. If missing, scaled 6.5 in screenshots are used. |
| iPhone 6.5 in (Face ID, large) | 1284 x 2778, 1242 x 2688, or the swaps | no | as above | Required if the app runs on iPhone and no 6.9 in screenshots are provided. |
| iPhone 6.1 in (Dynamic Island, medium) | 1179 x 2556, 1206 x 2622, or the swaps | no | as above | Apple's page lists this as the required iPhone size. If the UI is consistent, the highest required resolution is scaled down for the rest. |
| iPad 13 in | 2064 x 2752, 2048 x 2732, or the swaps | no | as above | Required if the app runs on iPad. |
| App preview video | up to 3 per localization and device size, 15 to 30 seconds, 500 MB, H.264 (`.mov`, `.m4v`, `.mp4`) or ProRes 422 HQ (`.mov`), 30 fps at most | no | New version for the default page | Poster frame defaults to 5 seconds in. Shown before screenshots. Captures of the app only (2.3.4). Processing can take up to 24 hours. |

Sources, seen 2026-12-17:
- https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications

The screenshot page also says screenshots become required for apps built with the iOS 27.1 SDK from April 2027. Other sizes (older iPhones, other iPads, Mac, Apple TV, Apple Vision Pro, Apple Watch) are on the same page.

## App Store: custom pages, tests, events, ratings

| Feature | Limit or rule | Indexed | Change needs | Source |
|---|---|---|---|---|
| Custom product pages | up to 70 per app. Each can vary screenshots, app previews, promotional text and keywords, plus an optional deep link on iOS 18 and iPadOS 18 or later. | keywords assigned to a page make it appear for those searches in place of the default page | No new app version. The page and its metadata need App Review approval. Edits to an approved page publish after approval. | https://developer.apple.com/app-store/custom-product-pages/ and https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions |
| CPP keywords | taken from the latest approved app version, assigned per localization, each keyword combination unique to one page, no maximum count stated | yes | page must be approved and visible before it is searchable | same two pages, and https://developer.apple.com/app-store/search/ |
| Product page optimization | up to 3 treatments against the original, icon, screenshots and app previews, runs 90 days or until stopped | no | New metadata needs App Review approval. Tests with alternate icons need every icon variant in the binary. Tests without alternate icons need no new version. | https://developer.apple.com/app-store/product-page-optimization/ |
| In-app event | name 30, short description 50, long description 120, internal reference name 64 (unique) | not stated (not confirmed, check in App Store Connect) | Must be approved before users see it. Up to 10 published at once, up to 15 approved per app, minimum 15 minutes, maximum 31 days from start, publish at most 14 days before start. | https://developer.apple.com/help/app-store-connect/offer-in-app-events/offer-in-app-events |
| Rating prompt | the system shows the prompt at most 3 times in 365 days when the person has not rated this app on the device. If they have rated, it shows again only for a new app version after more than 365 days. | no | Code change. Do not call it from a button tap. The call does nothing in TestFlight builds and always shows in development builds. | https://developer.apple.com/documentation/storekit/skstorereviewcontroller/requestreview(in:) |
| Reset summary rating | a checkbox on a version: reset the rating when that version is released | no | Needs the version to be submitted and released. Cannot be undone, applies to all storefronts at once, written reviews stay, role Admin or App Manager, iOS, macOS and tvOS, one platform at a time for universal apps. | https://developer.apple.com/help/app-store-connect/monitor-ratings-and-reviews/reset-an-app-summary-rating |

All seen 2026-12-17.

## App Store: App Review rules for metadata

| Guideline | Rule |
|---|---|
| 2.3.1 | Describe new features and changes specifically in the Notes for Review. Do not promote features or services the app lacks, or a false price. |
| 2.3.2 | Descriptions and screenshots must show which featured items need an extra purchase. |
| 2.3.3 | Screenshots show the app in use. Title art, login pages and splash screens alone do not count. Overlays are allowed. |
| 2.3.4 | Previews are video captures of the app. Narration and overlays are allowed. |
| 2.3.7 | Unique name, accurate keywords. No trademarked terms, popular app names, pricing information or other irrelevant phrases to game search. App names are limited to 30 characters. Names, subtitles, screenshots and previews carry no prices, terms or descriptions that do not belong to that metadata type. Subtitles must not reference other apps or make unverifiable product claims. Apple may change keywords it finds inappropriate. |
| 2.3.8 | Icons, screenshots and previews fit a 4+ rating. "For Kids" and "For Children" are reserved for the Kids Category. |
| 2.3.9 | You hold the rights to everything in icons, screenshots and previews. Use fictional account data. |
| 2.3.10 | No names, icons or imagery of other mobile platforms or alternative marketplaces. |
| 2.3.12 | Describe significant changes in What's New. Bug fix and performance updates can use a generic line. |

Source: https://developer.apple.com/app-store/review/guidelines/#2.3.7, seen 2026-12-17.

Guideline 2.3.7 does not name celebrities or competitors. Competitor names fall under "trademarked terms" and "popular app names", and the subtitle rule bars references to other apps. Treat a competitor name in any field as a rejection risk, and a celebrity name as a likely 2.3.1 or rights problem, not a rule Apple wrote down.

## Google Play: text fields

| Field | Limit | Indexed for search | Change needs | Notes |
|---|---|---|---|---|
| Title (app name) | 30 characters | yes in practice (Google does not publish the field list, not confirmed, check in Play Console) | No new app release. Store listing edits go through review in the Publishing overview. | One localized title per language. Full-width and half-width characters both count. |
| Short description | 80 characters | yes in practice (not confirmed) | as above | No emoji, emoticons, special characters or line breaks. No capitals for emphasis. No ranking or promo words ("Best", "#1", "Top", "New", "Discount", "Sale"). No calls to action ("download now"). No keywords added only for search. |
| Full description | 4000 characters | yes in practice (not confirmed) | as above | Write in everyday language, not a keyword list. Repetitive or unrelated keywords can violate policy. Testimonials must be attributed. |
| Developer name | no limit seen | not stated | as above | Same emoji, caps and ranking rules as the title. |

Sources, seen 2026-12-17:
- https://support.google.com/googleplay/android-developer/answer/9859152
- https://support.google.com/googleplay/android-developer/answer/9866151
- https://support.google.com/googleplay/android-developer/answer/13393723
- https://support.google.com/googleplay/android-developer/answer/9859654

Google's pages do not list which fields feed search. They say ranking mixes ratings, reviews, downloads and other signals with undisclosed weights, and they warn against stuffing. Treating title, short and full description as indexed is the working assumption, so mark any keyword plan that depends on it as an assumption.

## Google Play: graphics and video

| Asset | Limit | Change needs | Notes |
|---|---|---|---|
| App icon | 512 x 512, 32-bit PNG with alpha, at most 1024 KB | review through Publishing overview | No badges or text implying rank, price or Play categories. |
| Feature graphic | 1024 x 500, JPEG or 24-bit PNG, no alpha. Required. File size cap not stated (not confirmed, check in Play Console). | review | No rank, award, testimonial or price words. No calls to action. No store badges. Keep key content out of the cutoff zones. |
| Phone screenshots | 2 to 8. JPEG or 24-bit PNG, no alpha. Each side 320 to 3840 px. Long side at most 2.3 times the short side. Up to 8 MB each. | review | A tagline overlay should cover at most 20 percent of the image. Show the real app. |
| Tablet and Chromebook screenshots | at least 4 recommended, each side 1080 to 7680 px | review | 16:9 landscape or 9:16 portrait. |
| Foldable screenshots | 3 to 8, each side 960 to 3840 px, up to 8 MB | review | Optional. |
| Promo video | a YouTube video URL in the preview video field. Not a playlist or channel. No timecode parameters. Public or unlisted, embeddable, not age restricted, monetization off. | review | Optional, recommended for games. Only the first 30 seconds autoplay. |
| Image alt text | 140 characters | review | Do not start with "photo of" or "image of". |

Sources, seen 2026-12-17:
- https://support.google.com/googleplay/android-developer/answer/9866151
- https://support.google.com/googleplay/android-developer/answer/9859152

A phone short side of 1080 px or more is not stated as a rule for phone screenshots on these pages, so `scripts/screenshots.py` does not check it. The 1080 px figure applies to tablet and Chromebook screenshots.

## Google Play: custom listings, experiments, promotional content

| Feature | Limit or rule | Source |
|---|---|---|
| Custom store listings | up to 50. A listing can change name, icon, descriptions and graphics. Contact details, privacy policy and category stay shared. Targeting: country, pre-registration, search keywords, ads traffic, and user states such as lapsed, churned or buyers. Each country belongs to one listing. Each listing needs a unique URL parameter. Not auto-translated. Ads-targeted listings must be approved before they show. | https://support.google.com/googleplay/android-developer/answer/9867158 |
| Store listing experiments | One default graphics experiment (icon, feature graphic, screenshots) or up to five localized experiments (also descriptions) at a time. Up to 2 variants against the current listing. Adjustable confidence level, audience share, minimum detectable effect. Stops after 6 months. Test one attribute at a time. | https://support.google.com/googleplay/android-developer/answer/6227309 |
| Promotional content | Offers, time-limited events, major updates. Submit at most 60 days before the start, at least 4 days before for review, at least 14 days before when featuring is requested. Runs up to four weeks. Needs tagline, description, primary image without text, square image. Cannot be edited after submission. Image sizes and text limits are on a separate content guidelines page (not confirmed, check in Play Console). | https://support.google.com/googleplay/android-developer/answer/12932541 |

All seen 2026-12-17.

## Google Play: metadata policy

| Rule | Applies to |
|---|---|
| Title 30 characters or less | title |
| No emoji, emoticons or repeated special characters | title, icon, developer name |
| No ALL CAPS unless it is part of the brand name | title, icon, developer name |
| No text or images that show ranking or performance ("#1", "Popular"), price or promotion ("10% off", "free for limited time only"), or Play programs ("Editor's choice", "New") | title, icon, developer name |
| No misleading icon symbols (a fake message dot, a download symbol on an unrelated app) | icon |
| Do not use keywords or special characters to manipulate search ranking. Avoid repetitive or unrelated keywords. Avoid claims like "best game ever". | title, description |
| No unattributed or anonymous user testimonials | description |
| No celebrity name or brand logo without permission | all metadata |
| Screenshots and videos show the real app experience | graphics |

Source: https://support.google.com/googleplay/android-developer/answer/9898842, seen 2026-12-17. The preview asset page adds "Best", "#1", "Free" and "Million Downloads" as words to keep out of the feature graphic, screenshots and video: https://support.google.com/googleplay/android-developer/answer/9866151.

## Which script enforces which rule

`scripts/metadata.py` takes a listing JSON and enforces:

| Rule | Check |
|---|---|
| App Store name 30, subtitle 30, promotional text 170, description 4000, What's New 4000 characters; keyword field 100 bytes (UTF-8) | length error per field |
| Play title 30, short description 80, full description 4000 | length error per field |
| Keyword field wastes characters: a space next to a comma, an empty term, a duplicate term | warning |
| Keyword field repeats a word from the name or subtitle | warning (one-word-one-slot) |
| Keyword field holds `app`, `apps`, `game`, `games` (Apple: avoid generic terms) | warning |
| Keyword field holds `iphone`, `ipad`, `free` (common practice, not an Apple rule) | warning |
| Keyword field term of two characters or fewer | warning |
| Keyword field word whose singular or plural is already in the field, name or subtitle | warning |
| Subtitle repeats a word from the name | warning |
| A competitor name in any field | error |
| App Store name or subtitle holds `free`, `sale`, `discount`, `% off`, `$`, `€`, `£` (pricing, guideline 2.3.7) | warning |
| App Store name or subtitle holds `best` or `#1` (not named in 2.3.7; treated as an unverifiable claim) | warning |
| Play title or short description holds an emoji | error in title, warning in short |
| Play title or short description holds an ALL CAPS word that is not a brand term | error in title, warning in short |
| Play title or short description holds a term the metadata policy names: `#1`, `number one`, `app of the year`, `best of play`, `popular`, `editor's choice`, `new`, `% off`, `cash back`, `free for a limited time` | error in title, warning in short |
| Play title or short description holds a word only Google's guidance names: `best`, `top`, `free`, `sale`, `discount`, `million downloads` | warning in both |
| Play full description repeats a non-stopword more than `--max-repeats` times | warning (stuffing) |

`scripts/keyword_field.py` packs candidate terms into the 100 byte field: it drops words already in the name or subtitle, stopwords, duplicates, words of two characters or fewer and plurals of kept or name and subtitle words, and stops at the byte limit.

`scripts/screenshots.py` enforces:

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

- Plural forms beyond a trailing `s` or `es` (irregular plurals, other languages). The scripts only compare those two endings.
- App preview length (15 to 30 seconds), size (500 MB), codec and frame rate. Read them from the file in a video tool.
- Guideline 2.3.7 claims: unverifiable subtitle claims, references to other apps in the subtitle, trademarked terms that are not a listed competitor, irrelevant phrases.
- Guidelines 2.3.1 to 2.3.4, 2.3.8 to 2.3.12: honest description, screenshots that show the app in use, a 4+ standard for imagery, rights to all material.
- Whether a field is editable without a new version. Read the status in App Store Connect.
- Custom product page, custom store listing, in-app event and promotional content rules: counts, keyword uniqueness across pages, dates, image rules.
- Play icon (512 x 512, 32-bit PNG, 1024 KB), image alt text (140 characters), tagline share of a screenshot (20 percent), video settings, store badges in graphics.
- Play metadata policy beyond the listed word and format checks: misleading icon symbols, unattributed testimonials, celebrity names and logos, keywords used to manipulate ranking in prose that a repeat count misses.
- Play short description calls to action ("download now", "try now").
- Rating prompt frequency and the reset-rating choice. Both live in the app code and in App Store Connect.

## Values not confirmed

- App Store subtitle, keyword field, description and What's New: whether each can change without a new version.
- App Store in-app events: whether event text is indexed for search.
- App Store custom product page promotional text and name limits.
- Play feature graphic file size cap.
- Play promotional content image sizes and text limits.
- Which Play fields feed store search.
