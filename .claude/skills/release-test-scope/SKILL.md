---
name: release-test-scope
description: Decide how much to test when a deadline doesn't allow the full suite, by choosing among Risk-Weighted, Change Oriented and Usage-Driven Testing (Chapter 9), then document the confidence level and get a conscious sign-off from the right people.
---

# Release test scope under a deadline

The book's position: you'd always run every test; when reality doesn't allow it, take *calculated* risks, and only when senior management "understands and makes the conscious call". Use this when the release date is fixed and the test cycle has been squeezed.

## Steps
1. **Check whether you need this at all.** If the suite is fully automated, the book's answer is "Run 'em all". If the functionality is mission-critical, safety-related or regulated, partial testing isn't an option: the date moves, not the testing. Escalate.
2. **State the constraint precisely.** Days of QA capacity available vs needed, people available, and what's changed in this release.
3. **Pick the primary strategy** (you can combine them):
   - **Risk-Weighted Testing**: best default under time and cost pressure. Rank functionality by risk (impact if it fails × likelihood, plus dimensions such as customer visibility, money or data involved, complexity). Build the list by a quick brainstorm with developers, QA, the product owner and, ideally, a user; use analogy from past incidents.
   - **Change Oriented Testing**: best when the release modifies shared code or is mostly enhancements. Development and QA build the Change-Functionality Impact Matrix together: each change as a row, each functionality as a column, X where it impacts. Test every X, plus a smoke test of the rest.
   - **Usage-Driven Testing**: best when you know how users use the product (analytics, a survey, shadowing). Test the top quartile of usage thoroughly and smoke-test the rest.
4. **Draw the line.** Order the list and mark where the available capacity runs out. Above the line: full testing. Below: smoke or untested. Make the untested list explicit.
5. **State the confidence**, as the book does: "QA certified with <x>% confidence", plus what was not tested and the known risks. This label is for management and the record, not for customers.
6. **Get a conscious decision.** Present the line, the confidence and the residual risks to the people who own the business risk (product owner, your director). Record who decided and when. Offer the alternatives too: move the date, cut scope, or add a feature flag to limit exposure.
7. **Plan the aftercare.** Extra monitoring on below-the-line areas, a fast rollback path, and testing the remainder right after release.
8. **Feed it back.** After release, note which bugs escaped and whether they were above or below the line. That improves the next ranking.

## Questions to ask
- "What changed in this release, and which shared code did it touch?" (ask development)
- "Which three areas would hurt customers or revenue most if they broke?"
- "What do users actually do most in this product?"
- "What did the last two production incidents have in common?"
- "Who owns the decision to ship with this confidence level?"

## Output format
Fill `companions/09-quality-management/templates/release-test-scope-decision.md` and save it as `context/drafts/YYYY-MM-DD-release-test-scope-<release>.md`: the constraint, the strategy chosen and why, the ranked list with the line, the impact matrix if used, the confidence statement, the untested list, the residual risks, the decision-maker and date, and the aftercare plan.

## Quality check
- [ ] Mission-critical or regulated areas were excluded from partial testing.
- [ ] The strategy choice is justified by the release's nature.
- [ ] The line and the untested list are explicit.
- [ ] A confidence statement is written and shared with management.
- [ ] A named role made a conscious, recorded decision.
- [ ] Alternatives (date, scope, feature flag) were offered.
- [ ] An aftercare and feedback step is planned.
