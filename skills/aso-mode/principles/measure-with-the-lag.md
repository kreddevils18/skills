# Measure with the lag

Read a result only after the metadata is indexed, against an equal window before the change, in the same storefront.

- Write the change date in `aso/context.md` the day it goes live, not the day it was submitted.
- Wait until ranks settle and say how long. Compare 28 days after with 28 days before, or the same weeks last year for seasonal apps.
- App Store: the App Store search source in App Store Connect analytics. Play: acquisition by search in Play Console.
- Rank trackers and popularity scores are estimates. Label them.
- A custom product page keyword assignment goes live without app review once approved. Date it separately.
- Name what else could explain the number: a campaign, featuring, ratings, a new version, seasonality, a competitor, a tracking change.
- One rank check is not a baseline. Under about 30 keywords, call the result "directional" (`playbooks/report.md`). A failed lookup is unknown, not absence.
- Log the prediction before and the observation after with `scripts/outcomes.py`. `calibrate` shows whether the gate's verdicts held up.

## Evidence

Seen 2026-12-17.

- Source: analytics can be filtered to the App Store search source (WWDC26, https://developer.apple.com/videos/play/wwdc2026/8010/).
- Source: user behavior is a ranking input next to text relevance (https://developer.apple.com/app-store/search/).
- Not proven: how long ranks take to settle, since Apple publishes no index delay. Tested by: dated rank checks in `playbooks/report.md`.
- Not proven: the 28-day window and 30-keyword bar are conventions. Tested by: `scripts/outcomes.py` calibrate counts observations per verdict before any threshold moves.
