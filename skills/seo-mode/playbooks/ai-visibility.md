### AI visibility

**You own the gap list.** How ChatGPT, Gemini, Perplexity and Google AI answer about the market, and where the brand is missing.

1. Build prompts from the 5 awareness stages: unaware, problem aware, solution aware, product aware, most aware, plus People Also Ask. No search volume on a prompt. Keep branded and unbranded apart.
2. Quote with `openseo_estimate_ai_visibility_cost`, collect with `openseo_run_ai_visibility_check`. With no connector, ask each AI product by hand and save dated answers.
3. Under 10 prompts is "directional". A failed collection is unknown, never absence. Branded and unbranded get separate tables.
4. Sort each cited source by kind:
   - Our pages: answer in the opening lines, quotable facts, readable without JavaScript.
   - Competitor pages: read why it wins, improve our page for that intent, never copy.
   - Listicles and review sites: earn a place through Links.
   - Communities: answer honestly, affiliation disclosed, through Links.
   - Reference pages (docs, Wikipedia): fix what they say about the brand, sourced and neutral.
5. Check robots.txt and the response to AI search crawlers (OAI-SearchBot, PerplexityBot, Claude-SearchBot). Never block them. Training crawlers are the user's choice. Fixes go through Technical audit.
6. Owned-page fixes go through Refresh or New page. Third-party actions go through Links, as drafts.
7. Saved trackers and schedules (`openseo_save_ai_visibility_tracker`, `openseo_set_ai_visibility_schedule`) bill on a schedule and wait for the user.

**Reply:** prompt set with stage and branded flag, citations by source kind, where the brand is missing, the 3 changes most likely to get it cited, confidence label, spend.
