### Programmatic

**You own the pattern and the data skill. Delegate code, review both.** Input: a site whose own data could fill many pages of one pattern, such as "how to draw a {thing}" or "{tool} for {job}".

1. Find the pattern in the repo's data: a table, folder or list whose rows each answer one query. Map each row to the phrase a searcher types; asset ids are not phrases. Fewer than 20 values: single pages through New page instead.
2. Free checks, before any paid call:
   - Meaning: one SERP of the bare head term and of 3 values. When most results mean something else (a brand, a game, a breed), stop.
   - Phrasing: try 2 or 3 phrasings on 5 values with autocomplete and those SERPs. Keep the one whose results are pages like ours.
   - Unique fields: the fields each page could render that are unique to it. A field derived only from the row's name is not unique. Fewer than 3: stop.
3. Gate in stages (**demand-before-pages**, **price-before-you-pull**). Count values, not phrasing variants.
   - Volume and KD for every keyword, with `kd_source` on each row.
   - SERP, format and `meaning_match` only for rows with volume 10 or more and KD under 20.
   - Authority only for domains not in `references/strong-domains.txt`.
   - Fewer than 5 PASS values: stop. Every row goes to the backlog through `opportunities.py --backlog` with source `programmatic`, FAIL rows as dropped.
4. Read the top 5 for 3 PASS values (**the-serp-is-the-spec**). The same format on all 3, or the pattern holds two intents: pick one or stop.
5. Write the data skill in the site repo at `.claude/skills/<site>-seo-data/`. It is code that reads the repo's own data, so it lives with the repo; research notes still go to `$SEO_DATA`.
   - `SKILL.md` with `name` and `description` frontmatter, and sections: Source (paths in the repo), Record (fields, unique ones marked), Collect (the command), Check (the command), Refresh (which source change means a rerun).
   - A collect script in the repo's language that writes one record per PASS value to where the pages read it.
   - A check that fails when a record has fewer than 3 unique fields, or when more than 10% of records are thin.
6. Prove the data skill: run collect and check from its own `SKILL.md`, render 3 pages, and compare two of them. Pages that share most of their body text are a doorway set (`references/google-policies.md`): add unique data or cut values.
7. Hub and links: one hub page links every page; each page links 3 siblings and the hub.
8. First batch: at most 10 pages, through `playbooks/ship.md`. Release the rest only after 4 weeks, when at least half the batch is indexed.

**Reply:** pattern, values checked free and gated, PASS count, data skill path and its check output, page overlap, batch shipped, spend.
