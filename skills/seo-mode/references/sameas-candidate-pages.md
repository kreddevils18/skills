# Candidate pages for sameAs

Each row still needs the live checks in step 10 of `playbooks/entity.md` before it goes in. Which entity a row belongs to depends on step 2: for a company with several products, product-level rows go in that product's node, not in `Organization.sameAs`.

## Usually eligible

| Type | Examples | Entity level |
|---|---|---|
| Brand socials | X, Bluesky, Threads, Instagram, TikTok, YouTube channel, Pinterest, Facebook Page | The entity that owns the handle |
| Company pages | LinkedIn company page, Crunchbase, GitHub organization, F6S | Company |
| B2B review sites, once approved | G2, Capterra, GetApp, Software Advice, TrustRadius | Product (single-product brand: Organization) |
| B2B stack and directory profiles, once live | StackShare, SaaSHub, AlternativeTo, SourceForge, WebCatalog, e27 | Product |
| Consumer app stores | App Store page, Google Play page | Product (`MobileApplication`) |
| Review platforms with a claimed business page | Trustpilot | Company |

B2B products (SaaS sold to businesses or founders) mostly draw from the review, stack and directory rows. Consumer apps rarely qualify for G2 or Capterra. Their candidates are app store pages, socials and general directories such as AlternativeTo.

## Always excluded

| Page | Why |
|---|---|
| Launch posts (Product Hunt launch, TinyLaunch, PeerPush, Uneed, Fazier launches) | A dated event, not a stable profile of the entity |
| "Best X tools" or category lists | About many products |
| Project inside a personal profile (Peerlist, personal GitHub repo) | About the person, not the entity |
| Listing pending review, 404, or login-only | Not live; recheck after approval |
| Platform where signup is unfinished | No page exists yet |
| Wikidata item created by the founder | Often deleted as self-promotion; add only an item that survives on its own |
