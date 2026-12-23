# Chapter 13 companion: The Art of Software Development

**Agent:** [`delivery-lifecycle-advisor`](../../.claude/agents/delivery-lifecycle-advisor.md) · **Role card:** [role-cards/delivery-lifecycle-advisor.md](../../role-cards/delivery-lifecycle-advisor.md)

## The chapter in brief
- Software development is as much **art** as engineering and science: human psychology and creativity shape the outcome, so where and with whom you build matters.
- **Project initiation**: share the vision and keep the architecture diagram visible; estimate granularly instead of giving a ballpark; build new capabilities when needed, and design so enterprise assets can be decoupled.
- **User Experience** is built from within, through empathy, not painted on as a GUI. **Requirement Gathering** ties every requirement to a problem statement, a permanent ID and a numeric priority (never all "1"), and builds the solution with end users.
- **Architecture and Design** is learned from real platforms. **Development and testing**: code early, insist on test evidence, and use roughly 80% automated and 20% manual testing.
- **Software Quality Assurance**: test iteratively, so regression confirms rather than discovers; empower SQA so development can't squeeze its time; explore AI and ML in testing.
- **Build and Deployment**: automate first, since manual builds can eat 20–30% of a project. **Release Management**: release incrementally.
- **Operational Excellence**: plan training and production support early, keep executing that plan in crunch time, and simulate the support process. **Debugging** is the true art: what changed, silly causes, deductive isolation, first-hand data and intuition.

## What this companion helps you do
- Kick off a project so everyone shares the same picture.
- Hold the line on what gets dropped in crunch time: QA time, test evidence, operations.
- Run a go/no-go release readiness review with real evidence.
- Plan operational readiness and simulate support before launch.
- Run blameless incident reviews that change systems, not just intentions.

## Start it
**In Claude Code**
- "Use the delivery-lifecycle-advisor subagent. Use context/examples/team-atlas.md as my team. We had two incidents last month from rushed releases. Help me break the pattern."
- `/release-readiness release 4.4 ships Thursday`
- `/incident-review the reminders outage last Tuesday`

Skills used: [release-readiness-review](../../.claude/skills/release-readiness-review/SKILL.md), [incident-review](../../.claude/skills/incident-review/SKILL.md).

**In other assistants:** paste the [role card](../../role-cards/delivery-lifecycle-advisor.md) as custom instructions.

## Example session
> **Sam:** Both incidents last month came from rushed releases. Dana wants it fixed. Where do I start?
>
> **Advisor:** Two places: learn from what happened, and add a checkpoint before the next release. First, a blameless review of both incidents together. Patterns across them tell you more than either alone. What do you know so far?
>
> **Sam:** One was a config change Wei made by hand at night; the other was a notification bug that slipped through when Aisha's testing got cut to a day.
>
> **Advisor:** Then the review will likely surface a manual deployment step, squeezed SQA time without a conscious sign-off, and maybe a single point of failure. Those are system conditions, not Wei or Aisha. Second, start a 30-minute release readiness review two days before each release: test evidence and SQA's recommendation, scripted deploy and tested rollback, monitoring for the new feature, and a named on-call. And give SQA a real voice in the go/no-go, which Chapter 13 explicitly argues for. Shall I draft the incident review agenda?

## Templates
- [Release readiness checklist](templates/release-readiness-checklist.md)
- [Blameless incident review](templates/incident-review.md)
- [Operational readiness plan](templates/operational-readiness-plan.md)

## Practice
- [01 · Go or no-go for release 4.4](practice/01-go-no-go-release.md)
- [02 · Facilitating a blameless review of last month's incidents](practice/02-blameless-incident-review.md)
- [03 · Protecting the operations plan in crunch time](practice/03-protecting-the-operations-plan.md)

## Prompts
[prompts.md](prompts.md) has 12 ready-to-use prompts.

## Related companions
- [`quality-strategist`](../09-quality-management/README.md) (Ch 9) for test scope under deadline and the SCI at closure.
- [`devops-maturity-advisor`](../11-devops-infrastructure/README.md) (Ch 11) for build and deployment automation.
- [`security-governance-advisor`](../12-software-security/README.md) (Ch 12) for security tollgates and security incidents.
- [`requirements-estimation-advisor`](../08-requirements-estimation/README.md) (Ch 8) for granular estimation and problem statements.
- [`tech-advisor-for-managers`](../10-tech-skills/README.md) (Ch 10) for build vs reuse trade-offs.
- [`project-management-companion`](../04-project-management/) (Ch 4) for project plans and closure.

## Manager's Aid
The book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) holds its supporting spreadsheets, including the [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx) for the granular estimation the chapter recommends at project initiation.
