---
name: methodology-fit
description: Recommend a software development methodology (waterfall, iterative, Scrum or another agile flavor, hybrid such as Disciplined Agile Delivery, or a scaled model such as SAFe or Spotify) from context questions, with options, trade-offs, preconditions and a tailoring plan, written up as a methodology decision record. Use when starting a project, when the current process isn't working, or when the organization debates a methodology change. Based on Chapter 5.
---

# Methodology fit

Chapter 5: as a manager you "compare the situations and decide which SDLC methodology would be a good fit for your project and team." This skill makes that comparison explicit, honest about preconditions, and reversible.

## Steps
1. **Load context** (`context/team-context.md`, or offer `context/examples/team-atlas.md`).
2. **Frame the decision.** Write it as one question: "Which SDLC for <project/team>?" or "Should <org> adopt <framework>?" Ask what problem triggered it. If the answer is "everyone else does it", note that and keep digging.
3. **Ask the context questions** below (6 at a time max). Unknowns become assumptions to validate.
4. **Score the fit signals** in the table below. Don't average them mechanically; look for deal-breakers (for example, no business involvement rules out true Scrum).
5. **Draft 2–3 options.** Always include "improve what we have" as an option. For each: what it is in this context, why it fits, what it costs, preconditions, and the risk if preconditions fail.
6. **Check the agile preconditions** when any agile option is on the table, using `companions/05-methodologies/templates/agile-readiness-check.md`: business buy-in, people who believe in or are trained in agile, design and architecture skills in the team, CI/CD, organizational support for removing impediments, executive sponsorship, and respect for people.
7. **Recommend**, stating confidence and what would change your mind.
8. **Tailor.** Produce a tailoring plan (`templates/tailoring-plan.md`): adopt now, adapt, skip for now, how to train people, what to measure, and a review date (usually after 3–4 sprints or one release).
9. **Write the decision record** (`templates/methodology-decision-record.md`) and save to `context/drafts/YYYY-MM-DD-methodology-decision.md`.

> 🆕 Beyond the book: if the team relies heavily on AI coding assistants, add "review and test capacity" as a fit signal. Faster code generation can move the bottleneck to code review, testing and integration, which strengthens the case for XP practices (CI, TDD, pairing on complex changes) and a strict Definition of Done.

## Questions to ask
- **Requirements**: how stable and well understood are they? Is this a repeat of something done before?
- **Business involvement**: will a product owner or business representative be available and empowered, sprint after sprint?
- **Governance and contract**: fixed price, RFP, regulator or government sign-off? Must scope, cost and dates be stated upfront?
- **Team**: how many people, which roles, how multi-skilled? Are there skilled designers who also code?
- **Scale**: how many teams work on the same product? How heavy are dependencies between them?
- **Delivery capability**: CI/CD in place? How often can you release?
- **Architecture risk**: is there significant new architecture or integration?
- **Culture**: executive sponsorship? Are teams trusted to self-organize? How are impediments removed today?
- **Location**: collocated, hybrid or remote? Time zones?
- **The trigger**: what's not working now, and what would success look like in six months?

## Fit signals
| Signal | Points toward |
|---|---|
| Stable, repeatable requirements; few surprises; predictability valued above learning | Waterfall (rare) or iterative |
| Changing or uncertain requirements; users available for feedback | Agile (Scrum, XP) |
| No sustained business involvement | Iterative (not waterfall, not pure Scrum) |
| Upfront scope, cost and dates required by contract or regulator, but change expected later | Hybrid (e.g., DAD): baseline plan plus agile delivery |
| One team, multi-skilled, CI/CD in place | Scrum with XP practices |
| Many teams on one product with heavy dependencies | Scaled approach: SAFe principles, or a lighter coordination layer |
| Strong engineering culture valuing autonomy; many loosely coupled teams | Spotify-style squads, tribes, chapters and guilds |
| Unclear problem, user pain not understood | Add design thinking upfront, whatever the SDLC |
| Weak CI/CD | Fix CI/CD first; it is a precondition for agile success (Chapter 7) |

## Output format
1. Decision question and trigger
2. Context summary (facts and assumptions)
3. Options (2–3): description, fit, costs, preconditions, risk if preconditions fail
4. Recommendation and confidence; what would change it
5. Preconditions checklist (met / partly / not met, with actions)
6. Tailoring plan: adopt now, adapt, skip for now, training, measures, review date
7. People and change: who's affected, what changes on Monday, how it will be communicated

## Quality check
- [ ] The recommendation follows from the context answers, not from fashion.
- [ ] "Improve what we have" was considered seriously.
- [ ] Every option lists its preconditions and the failure mode if they're unmet.
- [ ] Business buy-in and CI/CD were explicitly assessed for any agile option.
- [ ] The tailoring plan has measures and a review date.
- [ ] The book's opinions are labeled as the author's views where they're debatable.
- [ ] The plan says how people will learn the new way of working.
