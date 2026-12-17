# Candidate pages for sameAs

Each row still needs the live checks in step 10 of `playbooks/entity.md`. In a company with several products, product-level rows go in that product's node, not `Organization.sameAs` (step 2).

## Usually eligible

| Type | Examples | Entity level |
|---|---|---|
| Brand socials | X, Bluesky, Threads, Instagram, TikTok, YouTube channel, Pinterest, Facebook Page | The entity that owns the handle |
| Company pages | LinkedIn company page, Crunchbase, GitHub organization, F6S | Company |
| B2B review sites, once approved | G2, Capterra, GetApp, Software Advice, TrustRadius | Product (single-product brand: Organization) |
| Stack and directory profiles, once live | StackShare, SaaSHub, AlternativeTo, SourceForge, WebCatalog, e27 | Product |
| App stores | App Store, Google Play | Product (`MobileApplication`) |
| Claimed review page | Trustpilot | Company |

Consumer apps rarely qualify for G2 or Capterra. Their candidates are store pages, socials and AlternativeTo.

## Always excluded

| Page | Why |
|---|---|
| Launch posts (Product Hunt, TinyLaunch, PeerPush, Uneed, Fazier) | A dated event, not a profile |
| "Best X tools" or category lists | About many products |
| Project inside a personal profile (Peerlist, personal GitHub repo) | About the person |
| Listing pending review, 404 or login-only | Not live; recheck after approval |
| Platform with unfinished signup | No page yet |
| Wikidata item created by the founder | Often deleted as self-promotion |
