---
name: estimation-approach
description: Choose an estimation model that fits the project (Chapter 8, "Choose the right Estimation Model"), cross-check with a second method, then facilitate a Delphi-style round with the team to converge on a range with documented assumptions.
---

# Estimation approach: choose the model, then run a Delphi round

Use this when someone needs an estimate for a feature, release or project and you want one you can defend. The book's advice: don't settle on one model; try two or three, and treat a big gap between them as a signal of unknowns.

## Part A: choose the models
1. **Describe the work and the moment.** What is being estimated? Where are you in the cone of uncertainty (idea, approved scope, detailed requirements, mid-build)? Who asked, and what decision will the estimate feed (go/no-go, budget, a date)?
2. **Profile the project** against the book's matrix factors: methodology (Agile or traditional), technology (object-oriented or not), type of system (transaction/MIS vs embedded or systems software), how much is written down (use cases? stories? a one-liner?), and whether the team has history on similar work.
3. **Shortlist two or three methods.**
   - Agile, OO, stories exist: **User Story Points** (team relative sizing) plus **Delphi**, with **Use Case Points** if use cases exist.
   - Early idea, little written down: **Heuristic top-down / estimation by analogy** to past projects, plus a quick **bottom-up** breakdown.
   - Transaction-heavy business system with clear inputs and outputs: **Function Point Analysis** as a cross-check.
   - Avoid **LOC/COCOMO** for modern OO work; the book calls LOC the biggest contributor to inaccuracy.
4. **Plan the arithmetic.** You don't need to hand-compute FPA or UCP. Use the calculators in the TPSD companion repo (`labs/ch10-estimation`) or the Manager's Aid `Project Cost Estimation Template.xlsx`.

## Part B: run a Delphi round with the team
The book's Delphi steps are: select the experts, brief them, collate their estimates, converge. With your own team:
1. **Select the estimators.** The people who'll build and test it, plus anyone with domain or integration knowledge. Include QA (testing effort is often forgotten) and DevOps if deployment changes. Aim for diversity so one group's bias doesn't skew it.
2. **Brief them.** Share the objective, scope boundary (including what's out), known assumptions, and the decision the estimate feeds. Ask for a breakdown at the most granular level that's practical.
3. **Collect estimates independently.** Each person gives best case, worst case and their key assumptions, privately, so the most senior voice doesn't anchor everyone.
4. **Collate and show the spread** anonymously. Where estimates differ widely, ask the high and low estimators to explain their assumptions. Those differences are your unknowns.
5. **Re-estimate.** Usually one or two more rounds. Stop when the range stabilizes, not when everyone agrees on one number.
6. **Record the result**: best case, worst case, the midpoint (the book suggests the average of best and worst case as a target), the assumptions, the risks, and the list of unknowns with an owner and a date to resolve each.
7. **Compare with the second method.** Within roughly 10–20%: good. Bigger gap: present a wider range and a plan to narrow it.

## Questions to ask
- "What would have to be true for the best case?"
- "What's the one thing most likely to blow up the worst case?"
- "What's outside the boundary, and does everyone agree?"
- "What are we assuming about who does the work and their experience?"
- "Which unknown, if resolved this week, would narrow the range most?"

## Output format
Fill `companions/08-requirements-estimation/templates/estimate-worksheet.md` and save it as `context/drafts/YYYY-MM-DD-estimate-<topic>.md`: models chosen and why, the Delphi rounds (spread per round), final best/worst/target, method comparison, assumptions, risks and unknowns with owners.

## Quality check
- [ ] At least two methods were used, and the gap between them is stated.
- [ ] Estimates were collected independently before discussion.
- [ ] QA, deployment, integration and operational work are in the breakdown.
- [ ] Every assumption is written down, including team competency.
- [ ] The output is a range with a target, never a lone number.
- [ ] Each unknown has an owner and a date.
- [ ] Nothing in the worksheet rates individuals.
