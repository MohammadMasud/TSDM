# Chapter 11 companion: DevOps and Infrastructure

**Agent:** [`devops-maturity-advisor`](../../.claude/agents/devops-maturity-advisor.md) · **Role card:** [role-cards/devops-maturity-advisor.md](../../role-cards/devops-maturity-advisor.md)

## The chapter in brief
- You'll most likely manage DevOps people or depend on a DevOps team, so you need the lingo and the mechanics.
- **Configuration Management**: team-scale development needs version management and a build-management tool (Ant for simple projects, Maven for complex ones) for repeatable builds.
- **Continuous Integration**: working software always in place, conformant to quality and unit-test policy; builds at least nightly, with reports shared with developers and management. Tools: Git, JaCoCo, SonarQube, Jenkins, CruiseControl, cloud CI/CD.
- **Cloud computing Infrastructure**: private, public and hybrid clouds; SaaS, PaaS and IaaS topologies.
- **AWS and the Well-Architected view**: cooking at home vs eating out; agile architecture decisions, data-driven capacity, blue-green deployment, ecosystem services, and a realistic cost model (lease vs buy).
- **DevOps**: build, deploy and monitor automatically. Source code management, CI automation with static analysis, controlled production deployment, and continuous monitoring.

## What this companion helps you do
- Get an honest picture of how your team builds, deploys and monitors.
- Find and fix single points of failure, starting with people.
- Choose the two or three improvements that cut the most risk.
- Talk about cloud options and costs without hand-waving.
- Baseline team delivery performance with DORA metrics (🆕 beyond the book).

## Start it
**In Claude Code**
- "Use the devops-maturity-advisor subagent. Use context/examples/team-atlas.md as my team. Only Wei understands the pipeline. Where do I start?"
- `/devops-maturity assess our pipeline before the Brightpath SSO work`

Skill used: [devops-maturity-assessment](../../.claude/skills/devops-maturity-assessment/SKILL.md).

**In other assistants:** paste the [role card](../../role-cards/devops-maturity-advisor.md) as custom instructions.

## Example session
> **Sam:** Wei is the only one who understands the deployment pipeline, and he's 50% on another team. Last week a deploy failed while he was in their sprint review, and we waited three hours.
>
> **Advisor:** That's your riskiest constraint: a bus factor of 1 on the path to production, held by someone who's already stretched. It's a system problem, not a Wei problem. Before buying any tool, let's walk the last release. Which steps are manual, and which only Wei can do?
>
> **Sam:** He runs a script from his laptop for production and edits config by hand.
>
> **Advisor:** Then I'd propose three moves for the quarter: (1) pair Wei with one developer (Marcus, maybe, which could also re-engage him) to write a runbook and run the next two deploys together; (2) move the laptop script into the CI server so production deploys are scripted, approval-based and logged; (3) start tracking change failure rate and time to restore, since your division goal is a change failure rate under 15%. And you'll need to talk with Wei's other manager about protecting his time for this. Want the bus-factor plan template?

## Templates
- [DevOps maturity scorecard](templates/devops-maturity-scorecard.md)
- [Pipeline bus-factor plan](templates/pipeline-bus-factor-plan.md)

## Practice
- [01 · Wei is the pipeline: removing a single point of failure](practice/01-wei-single-point-of-failure.md)
- [02 · Making the case for pipeline investment to Dana](practice/02-pipeline-investment-case.md)

## Prompts
[prompts.md](prompts.md) has 10 ready-to-use prompts.

## Related companions
- [`security-governance-advisor`](../12-software-security/README.md) (Ch 12) for pipeline security, secrets and deployment hardening.
- [`delivery-lifecycle-advisor`](../13-art-of-software-development/README.md) (Ch 13) for build, deployment, release management and operational excellence.
- [`quality-strategist`](../09-quality-management/README.md) (Ch 9) for automated tests and quality gates.
- [`tech-advisor-for-managers`](../10-tech-skills/README.md) (Ch 10) for architecture choices that drive infrastructure.
- [`manager-ops-partner`](../01-software-development-manager/) (Ch 1) for shared-resource and budget conversations.

## Manager's Aid
The book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) holds its supporting spreadsheets. If you want to see a working pipeline, the TPSD companion repo includes developer-level CI/CD material; this companion stays at the manager's level.
