---
name: test-strategy-review
description: Review a Test Strategy or Test Plan from the manager's seat using the Chapter 9 SQA process (strategy, plan, cases, environment, test data, execution, communicating results), find the gaps, and agree improvements with the QA lead without taking over QA's job.
---

# Test strategy review

Use this when your QA lead shares a Test Strategy or Test Plan, when there isn't one, or when releases keep surprising you. The book recommends reviewing the strategy with the development lead, analyst lead and architect. Your job as manager is to ask whether it is complete, realistic and empowered, not to rewrite it.

## Steps
1. **Gather the artifacts.** Test Strategy, current Test Plan(s), a sample of test cases, the last release's bug metrics, and how test environments and data are created. If there's no strategy, the first outcome is agreeing that one gets written and by whom.
2. **Walk the SQA process, stage by stage.** For each stage, ask the questions below and mark it strong / partial / missing:
   - **Strategy**: which areas (database, UI, business logic, server side, integrations, performance, security) are covered, and by which kind of testing? Who reviewed it?
   - **Plan**: is there a plan per release or component, with entry and exit criteria?
   - **Cases and scenarios**: inputs and expected outcomes; traceable to requirements; positive *and* negative cases where it matters.
   - **Environment**: automated and repeatable, or hand-built and fragile?
   - **Test data**: scripted creation and clean-up? Any production data, and is it masked?
   - **Execution**: in a test-management tool with a workflow?
   - **Communicating results**: evidence and reproduction steps for every bug; agreed severity and priority scales; a regular triage meeting; progress metrics.
3. **Check the automation balance.** Do developer unit tests and QA automation complement each other? Is anyone chasing 100% coverage as a silver bullet? (Chapter 13 suggests about 80% automated, 20% human testing as a rule of thumb.)
4. **Check empowerment.** Can QA block a release? What happened last time the schedule slipped into QA time?
5. **Check the fallback.** If the deadline doesn't allow the full suite, does the strategy say which alternative (risk-weighted, change-oriented, usage-driven) applies and who approves it?
6. **Agree three improvements**, with an owner and date each. Fewer, finished improvements beat a long wish list.

## Questions to ask the QA lead
- "Which area of the product worries you most, and does the strategy reflect that?"
- "How long does it take you to get a clean test environment?"
- "Which bugs bounce back and forth between dev and QA? Why?"
- "If you had two fewer days next release, what would you cut, and who would you want to approve that?"
- "What do you need from me that you're not getting?"

## Output format
Fill `companions/09-quality-management/templates/test-strategy-review-checklist.md` and save it as `context/drafts/YYYY-MM-DD-test-strategy-review.md`: a stage-by-stage table (strong / partial / missing, with evidence), the automation and empowerment findings, the fallback plan, and three improvements with owners and dates.

## Quality check
- [ ] Every SQA stage was assessed with evidence, not impressions.
- [ ] The QA lead's top worry is reflected in the findings.
- [ ] Environments and test data were examined, not skipped.
- [ ] A fallback strategy for deadline pressure exists or is an action.
- [ ] No more than three improvements, each owned and dated.
- [ ] Nothing in the review rates individual testers or developers.

> 🆕 Beyond the book: you can ask an AI assistant to pre-review a test plan against the strategy and requirements and list untested areas or missing negative cases. Share its list with the QA lead as questions, not verdicts. If the team uses AI to generate tests, add a check: are AI-generated tests reviewed for meaningful assertions, and is AI-generated product code held to the same test-evidence bar?
