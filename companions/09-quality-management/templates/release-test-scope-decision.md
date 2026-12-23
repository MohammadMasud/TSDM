# Release test scope decision

<!-- Chapter 9, "How much testing is enough" and "Alternative strategies of Software Testing". Use ONLY when the full test cycle can't run, and get a conscious decision. Save filled copies to context/drafts/YYYY-MM-DD-release-test-scope-<release>.md. -->

**Release:**
**Release date:**
**QA capacity needed vs available:** <!-- e.g., 5 days needed, 2 available -->
**Mission-critical, safety-related or regulated functionality in scope?** <!-- If yes: STOP. Those areas get full testing; escalate the date. -->

## 1. Strategy chosen
- [ ] Risk-Weighted Testing
- [ ] Change Oriented Testing
- [ ] Usage-Driven Testing

**Why this fits this release:**

## 2a. Risk-weighted list (if used)
| Rank | Functionality | Impact if it fails (1–5) | Likelihood (1–5) | Other dimensions | Score | Above / below line |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
<!-- Built by: brainstorm / Delphi / analogy / quantitative. List who took part (roles). -->

## 2b. Change-Functionality Impact Matrix (if used)
<!-- Rows: changes or components. Columns: functionality. X = impacted. Built by development AND QA together. -->
| Change \ Functionality | | | | |
|---|---|---|---|---|
| | | | | |
| | | | | |

## 2c. Usage ranking (if used)
| Feature | Usage rank / source | Thorough test or smoke |
|---|---|---|
| | | |
<!-- Source: survey of business users / shadowing / analytics / expert judgment (least preferred). -->

## 3. The line
- **Fully tested:**
- **Smoke-tested only:**
- **Not tested:**

## 4. Confidence statement
> "QA certified with ___% confidence." <!-- For management and the record, not for customers. -->

**Residual risks:**

## 5. Alternatives offered
- Move the date to:
- Cut scope:
- Feature flag or limited rollout:

## 6. Decision
- **Decision:** ship as scoped / move date / cut scope / other
- **Decided by (roles):**
- **Date:**

## 7. Aftercare
- Extra monitoring on:
- Rollback path:
- Remaining tests scheduled for:
- After-release check: which escaped bugs were above / below the line?
