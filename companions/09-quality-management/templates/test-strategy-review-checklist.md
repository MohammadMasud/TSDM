# Test strategy review checklist

<!-- Chapter 9, "SQA Process". A manager's review, done WITH the QA lead. Save filled copies to context/drafts/YYYY-MM-DD-test-strategy-review.md. -->

**Product / release:**
**Strategy owner (role):**
**Reviewed with:** <!-- book's recommendation: development lead, analyst lead, architect -->
**Date:**

## 1. Stage by stage
| SQA stage | Strong / partial / missing | Evidence | Question or gap |
|---|---|---|---|
| Test Strategy: areas covered (DB, UI, business logic, server side, integrations, performance, security) | | | |
| Test Plan per release / component, with entry and exit criteria | | | |
| Test Cases and Scenarios: traceable, with positive and negative cases | | | |
| Test Environment: automated, repeatable, clean | | | |
| Test Data Management: scripted creation and clean-up; production data masked | | | |
| Execute Test: tool and workflow | | | |
| Communicate Test Result: evidence, reproduction steps, severity and priority, triage cadence | | | |
| Progress metrics | | | |

## 2. Automation balance
- Developer unit tests and QA automation complement each other? <!-- yes / partly / no -->
- Chasing 100% coverage as a silver bullet?
- Where does human (exploratory) testing add the most value?

## 3. Empowerment
- Can QA block a release? Who overrides, and how is it recorded?
- What happened the last time development slipped into QA time?

## 4. Fallback under deadline pressure
- Which alternative strategy applies: risk-weighted / change-oriented / usage-driven?
- Who approves partial testing, and how is the confidence level communicated?

## 5. AI-assisted work (🆕 beyond the book)
- Is AI-generated code held to the same review and test-evidence bar?
- Are AI-generated tests reviewed for meaningful assertions, not just coverage?

## 6. QA lead's top worry
<!-- In their words. -->

## 7. Three improvements
| Improvement | Owner (role) | Due |
|---|---|---|
| | | |
| | | |
| | | |
