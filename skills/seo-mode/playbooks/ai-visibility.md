### AI visibility

**You own the gap list.** How ChatGPT, Gemini, Perplexity and Google AI answers talk about the market, and where the brand is missing.

1. Build the prompt set from the 5 awareness stages: unaware, problem aware, solution aware, product aware, most aware. Add People Also Ask questions for the market. Never attach search volume to a prompt. Keep branded prompts apart from unbranded ones.
2. Quote the check with `openseo_estimate_ai_visibility_cost`, then collect answers with `openseo_run_ai_visibility_check`. With no connector, ask each prompt in each AI product by hand and save the answers with the date. Keep the raw answers in files.
3. Read the results by prompt:
   - Under 10 prompts, label the result "directional".
   - A failed collection is unknown, never absence.
   - Report branded and unbranded visibility in separate tables.
4. Sort every cited source into one of five kinds, and give each kind its own action:

| Source kind | Action |
|---|---|
| Our own pages | Improve the page: answer in the opening lines, facts a model can quote, readable without JavaScript |
| Competitor pages | Read the cited page and the reason it wins; improve our page for that intent, never copy it |
| Listicles and review sites | Earn a place on the list through the Links playbook |
| Communities (Reddit, forums) | Answer the question honestly with the affiliation disclosed, through the Links playbook |
| Reference pages (docs, Wikipedia) | Fix what the reference says about the brand, sourced and neutral |

5. Check access: robots.txt and the response to AI search crawlers (OAI-SearchBot, PerplexityBot, Claude-SearchBot). Never block them. Training crawlers are a separate choice for the user. A fix goes through the Technical audit playbook.
6. Owned-page fixes go through Refresh or New page. Third-party actions go through Links, as drafts for the user.
7. Saved trackers and schedules (`openseo_save_ai_visibility_tracker`, `openseo_set_ai_visibility_schedule`) bill on a schedule. They wait for the user.

**Reply:** the prompt set with stage and branded or not, who gets cited by source kind, where the brand is missing, the three changes most likely to get it cited, the confidence label, spend.
