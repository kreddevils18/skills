# Win the first screen

Most people decide from what they see before they scroll: the icon, the name, the subtitle (Play: short description), the rating and the first three screenshots. A visit that does not convert makes more traffic worthless. Fix conversion on the first screen before buying or earning more impressions.

- Say what the app does for the user in the first screenshot caption, with the benefit first. The feature name is second.
- The icon, name and first screenshot must agree on one promise. A screenshot that shows a different app than the subtitle describes loses the tap.
- Check every screenshot set with `scripts/screenshots.py` for store, device, size, count, orientation and alpha before upload.
- The first three screenshots carry the story alone. Anything after them is for people who are already interested.
- The rating and its count sit next to the icon. If the rating is the weak point, `playbooks/ratings-reviews.md` comes before a new screenshot set.
- Compare against the top 5 from the store search (**the-store-is-the-spec**). The aim is to be easy to pick, not to be different.
- Custom product pages and Play custom store listings let one audience see a first screen built for it. Use them for a distinct audience or keyword group, not for cosmetic variants.
- A change to the first screen is a conversion test candidate (**test-one-variable**).

The sign you skipped this: a plan to raise store search rank for an app whose product page converts no better than the top 5's.

## Evidence

Seen 2026-12-17.

- Source: the first one to three screenshots appear in App Store search results when no app preview is available (https://developer.apple.com/app-store/product-page/).
- Source: Google asks you to put real app UI in the first three screenshots (https://support.google.com/googleplay/android-developer/answer/9866151).
- Source: user behavior such as downloads and ratings is an App Store ranking input, so a page that converts better also feeds rank (https://developer.apple.com/app-store/search/).
- Not proven: that fixing conversion first beats buying more traffic for a given app. Tested by: a product page optimization test or Play store listing experiment on one first-screen element (`playbooks/conversion-test.md`), with the result in the research log.
