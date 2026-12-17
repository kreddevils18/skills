# Measure with the lag

Store search moves after the change is live, not when it is written. A rank or download change means something only after the new metadata is indexed, against an equal window before the change, in the same storefront.

- Write the change date in the research log (`aso/context.md`) the day the version or metadata goes live in the store, not the day it was submitted.
- Allow for the index delay after release. Do not read a result in the first days. Wait until ranks have settled, and say how long you waited. Confirm timing in App Store Connect / Play Console if it matters to the decision.
- Compare equal windows (28 days after against 28 days before, or the same weeks last year for seasonal apps).
- On the App Store, Apple says App Store Connect gives no keyword-level data. Use the App Store search source in App Store Connect analytics for search impressions, product page views and downloads. It is organic search when no Apple Ads run. On Play, use the acquisition by search view in Play Console.
- Rank trackers and popularity scores are estimates. Label them so. Store analytics are the measured truth for the app's own numbers.
- Custom product page keyword assignment goes live without app review once the page is approved. Date it separately from the version release.
- Name what else could explain the number: an Apple Ads or Play campaign, featuring, a rating change, a new version, seasonality, a competitor's update, a tracking change.
- One rank check is not a baseline. Two checks that disagree on the same day are noise, not a trend.
- Under about 10 keywords, label the result "directional". A failed lookup is unknown, not absence.
- Log the prediction before the change and the observation after with `scripts/outcomes.py`. `calibrate` shows whether the gate's verdicts held up.

The sign you skipped this: "ranks went up" with one date and no window.

## Evidence

Seen 2026-12-17.

- Source: App Store Connect analytics can be filtered to the App Store search source, which is organic search when no Apple Ads run (Apple, App Store Connect Group Lab, WWDC26, https://developer.apple.com/videos/play/wwdc2026/8010/).
- Source: user behavior (downloads, ratings, reviews) is an App Store ranking input next to text relevance (https://developer.apple.com/app-store/search/).
- Not proven: how long ranks take to settle after a release. Apple publishes no index delay. Tested by: dated rank checks in `playbooks/report.md`.
- Not proven: the 28-day windows and the 10-keyword "directional" bar are conventions, not store rules. Tested by: `scripts/outcomes.py` calibrate reports how many observations each verdict has before any threshold moves.
