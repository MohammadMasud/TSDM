---
name: tech-roadmap-and-strategy-memo
description: Draft a technology vision and strategy memo with a 1–3 year now/next/later roadmap across the three lenses from TSDM Chapter 2 (product and tech stack, process, people and skills), tied to company goals, with options, a clear ask and a people plan. Used by /tech-strategy-memo and the leadership-advisor subagent.
---

# Tech roadmap and strategy memo

Grounded in TSDM Chapter 2, "Manager as a Leader": Technology Leadership (a 1–3 year roadmap with short-term and medium-term milestones; review the stacks; invest or launch a transformational program; process improvement; people and skills alignment; retrain or adjust) and Strategic Leadership (iterate the draft, then get buy-in).

## Steps
1. **Load context.** Read `context/team-context.md`. If it doesn't exist, ask whether to use `context/examples/team-atlas.md` or ask the questions below.
2. **Set the altitude and audience.** Is this memo team-level, input to a director's roadmap, or company-level? Who reads it first? Remind a new manager that the book doesn't expect company-wide strategic leadership in the first few years, and that a team-level memo aligned to the company roadmap is a strong start.
3. **Anchor on the vision.** Write the company goal(s) and the division goal(s) in one line each. Every later item must trace back to one of them.
4. **Assess the current state across three lenses.** For each lens, list what to *invest more in (aligned with the vision and trends)* and what is a *gap (needs a transformational program)*:
   - Product & Tech stack
   - Process (the book warns this is often overshadowed by technology)
   - People & Skills (current skills vs. skills needed for the direction; retrain or adjust)
   > 🆕 Beyond the book: In People & Skills, include AI-assisted development: which tools are allowed, the review standards for AI-generated code, and the skills developers need to use these tools well.
5. **Generate 2–3 options** (for example, incremental, targeted investment, or a transformational program). For each, give cost (as an estimate band), time to value, risk, who is affected, and what you stop doing.
6. **Recommend one option** and explain why in three sentences or fewer.
7. **Lay out the roadmap**: now (0–6 months), next (6–18 months) and later (18–36 months). Each milestone has an owner role, a measurable outcome and the goal it serves. Use `companions/02-manager-as-leader/templates/technology-roadmap.md`.
8. **Write the people plan**: skills gaps, the retraining program, hiring needs (hand off to `manager-ops-partner` for budget and hiring detail), and how the team will hear about it. Default to retraining over replacement.
9. **Write the ask**: exactly what you need from the reader (money, headcount, time, a decision) and by when.
10. **List risks and assumptions**, and mark every number that finance must verify.
11. **Plan the iteration**: name a trusted review group for the draft (the book's draft → review → refine → finalize loop). Then suggest the `roadmap-buy-in-campaign` skill.
    > 🆕 Beyond the book: Offer a red-team pass where you play the most skeptical reader and list the five hardest questions.
12. **Save** to `context/drafts/YYYY-MM-DD-tech-strategy-memo.md`, using `companions/02-manager-as-leader/templates/tech-vision-and-strategy-memo.md`.

## Questions to ask (only those not answered by context)
- What are the company's and the division's goals this year, and over 1–3 years?
- What is the current product and tech stack, and where does it hurt (incidents, slow delivery, cost, skills)?
- What technology trends matter for your product?
- Which skills does the team have, and which will it need?
- Who decides on investment, and what do they care about most?
- What constraints are there (budget, headcount, deadlines, customer commitments)?

## Output format
```
# <Memo title>: <one-line vision>
**Audience / altitude:** …   **Ask:** …   **Decision needed by:** …
## 1. Why now (goals and trends)
## 2. Where we are (3 lenses: invest / gap)
## 3. Options considered (table: option | cost band | time to value | risk | who is affected)
## 4. Recommendation
## 5. Roadmap (now / next / later)
## 6. People and skills plan
## 7. Risks and assumptions (numbers to verify)
## 8. Success measures
## 9. Next steps and review group
```
Keep it to two pages of reading.

## Quality check
- [ ] Every roadmap item traces to a named company or division goal.
- [ ] All three lenses are covered; Process and People are not an afterthought.
- [ ] At least two real options are compared, including "do less".
- [ ] The ask is specific (what, how much, by when).
- [ ] Milestones are measurable and have short-term and medium-term horizons.
- [ ] The people plan defaults to retraining, names no individuals, and flags HR wherever roles would change.
- [ ] Estimates are labeled, and finance verification is noted.
- [ ] The scope fits the manager's real sphere of influence.
