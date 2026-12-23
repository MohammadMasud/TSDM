# Chapter 9 companion: Software Quality Management

**Agent:** [`quality-strategist`](../../.claude/agents/quality-strategist.md) · **Role card:** [role-cards/quality-strategist.md](../../role-cards/quality-strategist.md)

## The chapter in brief
- **SQA Process**: SQA certifies software against company policy, and should be empowered so nothing goes around it. The author always treated SQA as his ally. Automated tests complement developers' unit tests, but 100% automated coverage is no silver bullet.
- **The SQA artifacts and steps**: Test Strategy (reviewed with the development lead, analyst lead and architect), Test Plan, Test Cases and Scenarios, automated Test Environments, Test Data Management, Execute Test and **Communicate Test Result** (evidence, reproduction steps, severity and priority, triage meetings, progress metrics).
- **How much testing is enough for software?**: it depends on how (fully automated: run them all), what (mission-critical: test 100%) and why. Under deadline, target testing with the Goldilocks principle and the 80/20 rule, and release with a stated confidence such as "QA certified with 80% confidence".
- **Alternative strategies of Software Testing**: **Risk-Weighted Testing** (rank functionality by risk), **Change Oriented Testing** (a Change-Functionality Impact Matrix built by dev and QA together) and **Usage-Driven Testing** (test what users use most). Use them only when senior management consciously accepts the trade-off.
- **Debugging is more of an art than science**: silly root causes, what changed, one change at a time, localize to buy time, vendor ping-pong.
- **Software Confidence Index (SCI)**: one index combining weighted Technical Factors and Business (end-user) Factors, so release closure becomes measurable and comparable over time, plus the author's answers to two skeptics.

## What this companion helps you do
- Review your QA lead's test strategy as a manager: ask the right questions without taking over.
- Make a conscious, documented test-scope decision when the deadline won't move.
- Run triage and quality metrics that build trust between developers and QA.
- Close each release with an SCI conversation and a trend line.
- Set ground rules for AI-generated code and tests.

## Start it
**In Claude Code**
- "Use the quality-strategist subagent. Use context/examples/team-atlas.md as my team. Aisha says testing always gets squeezed. Help me fix that."
- `/test-strategy review Aisha's strategy for the SSO release`
- `/release-test-scope release is Friday, Aisha needs 5 days of testing and has 2`
- `/sci-review closing out the 4.2 release`

Skills used: [test-strategy-review](../../.claude/skills/test-strategy-review/SKILL.md), [release-test-scope](../../.claude/skills/release-test-scope/SKILL.md), [sci-review](../../.claude/skills/sci-review/SKILL.md).

**In other assistants:** paste the [role card](../../role-cards/quality-strategist.md) as custom instructions.

## Example session
> **Sam:** Release is Friday. Aisha needs five days of regression and has two. Jordan says "just test the important stuff".
>
> **Strategist:** "The important stuff" is a strategy only if you write it down. Chapter 9 gives three options. What's in this release: mostly new features, or changes to shared code?
>
> **Sam:** Mostly a refactor of the notification service that a lot of features call.
>
> **Strategist:** Then lead with **Change Oriented Testing**. Ask Priya or Marcus to sit with Aisha for 45 minutes and build the Change-Functionality Impact Matrix: each change as a row, each feature as a column, an X where it's affected. Test every X, smoke the rest, and layer a quick risk ranking on top for billing. Aisha then labels the result honestly, for example "QA certified with 70% confidence", with the untested list attached. The key step: Jordan and Dana sign off on that confidence consciously, or choose to move the date. Want the decision template?

## Templates
- [Test strategy review checklist](templates/test-strategy-review-checklist.md)
- [Release test scope decision](templates/release-test-scope-decision.md): risk ranking, impact matrix, usage ranking and sign-off
- [SCI scorecard](templates/sci-scorecard.md)

## Practice
- [01 · Two days instead of five: choosing the release test scope](practice/01-squeezed-release-test-scope.md)
- [02 · Reviewing the test strategy with Aisha (and the AI-generated tests)](practice/02-test-strategy-review-with-aisha.md)
- [03 · Running the SCI closure meeting](practice/03-sci-closure-meeting.md)

## Prompts
[prompts.md](prompts.md) has 12 ready-to-use prompts.

## Related companions
- [`delivery-lifecycle-advisor`](../13-art-of-software-development/README.md) (Ch 13) for the full go/no-go and operational readiness.
- [`security-governance-advisor`](../12-software-security/README.md) (Ch 12) for security test cases and vulnerability thresholds.
- [`devops-maturity-advisor`](../11-devops-infrastructure/README.md) (Ch 11) for test environments and CI quality gates.
- [`requirements-estimation-advisor`](../08-requirements-estimation/README.md) (Ch 8) when testing effort is missing from the estimate.
- [`metrics-goals-advisor`](../14-art-of-management/) (Ch 14) for quality goals across the organization.

## Manager's Aid
Browse the book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) for its spreadsheets. For SCI and test-strategy arithmetic, use `labs/ch08-quality-strategies` in the TPSD companion repo.
