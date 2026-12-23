# Chapter 12 companion: Software Security

**Agent:** [`security-governance-advisor`](../../.claude/agents/security-governance-advisor.md) · **Role card:** [role-cards/security-governance-advisor.md](../../role-cards/security-governance-advisor.md)

## The chapter in brief
- As the manager, **you are responsible** for the security of the software you build and run. Security must move from reactive and bolted-on to proactive and built-in: a cultural change where it's everyone's job across the SDLC.
- **The Goal of Software Security**: Confidentiality, Integrity and Availability (CIA), considered in every phase.
- **Phases of Secure Software Development**: Planning, Execution, Monitoring and Controlling, as a cycle.
- **Planning** (the most overlooked): SMART security goals, SDLC **tollgates** with pass criteria, a **threat model**, security in the development plan, a security test strategy, **documented security assumptions** and a **Security Response Plan**.
- **Execution**: security requirements and abuse cases; security designed alongside function (encryption, masking, safe frameworks, logging, data tracing); static analysis that blocks critical findings; security tests as a release precondition; and deployment security (OS, platform, network, physical).
- **Monitoring** never stops: code scans, access logs, unauthorized attempts, data movement, resource anomalies, periodic pen, stress and load tests; automated, quantified and visual.
- **Controlling**: act on monitoring, even temporarily shutting down to limit damage; patch promptly; feed lessons back into planning. Security is "more of a culture than a process".

## What this companion helps you do
- Turn "we should be secure" into SMART goals, tollgates and owners.
- Sponsor a threat model and documented assumptions without doing the engineers' job.
- Set a security review cadence that fits your existing meetings.
- Prepare for the moment monitoring flags something.
- Set rules for AI-generated code and dependencies (🆕 beyond the book).

## Start it
**In Claude Code**
- "Use the security-governance-advisor subagent. Use context/examples/team-atlas.md as my team. We're adding SSO for Brightpath Schools. What should I put in place?"
- `/security-review-cadence Task Manager with SSO and the reporting dashboard`

Skill used: [security-governance-plan](../../.claude/skills/security-governance-plan/SKILL.md).

**In other assistants:** paste the [role card](../../role-cards/security-governance-advisor.md) as custom instructions.

## Example session
> **Sam:** Brightpath SSO starts next sprint. Priya wants to just start coding. What do I actually need to do as the manager?
>
> **Advisor:** SSO is a security feature, so Chapter 12's Planning phase comes before code. Your job isn't to design it; it's to make sure five things exist: (1) two or three SMART goals, e.g., "zero critical scanner findings in the SSO module at release" and "every login and failed login logged"; (2) tollgates, such as security requirements signed off by your security officer before development; (3) a threat model, a 90-minute session Priya leads (identity provider outage, token theft, misconfigured roles exposing other schools' data); (4) written assumptions: today it's teachers on school networks, but will students log in from home?; (5) a response plan: who can disable SSO login if something goes wrong. Student data is involved, so loop in your security team and compliance early. Want the one-page plan?

## Templates
- [Security plan on a page](templates/security-plan-on-a-page.md)
- [Security tollgate checklist](templates/security-tollgate-checklist.md)
- [Security review cadence](templates/security-review-cadence.md)

## Practice
- [01 · Planning security for Brightpath SSO before anyone codes](practice/01-sso-security-planning.md)
- [02 · Monitoring flags unusual data exports: the controlling decision](practice/02-unusual-data-export-controlling.md)

## Prompts
[prompts.md](prompts.md) has 10 ready-to-use prompts.

## Related companions
- [`quality-strategist`](../09-quality-management/README.md) (Ch 9) for security test cases and evidence.
- [`devops-maturity-advisor`](../11-devops-infrastructure/README.md) (Ch 11) for pipeline and deployment hardening.
- [`tech-advisor-for-managers`](../10-tech-skills/README.md) (Ch 10) for security-relevant architecture trade-offs.
- [`delivery-lifecycle-advisor`](../13-art-of-software-development/README.md) (Ch 13) for blameless incident reviews.
- [`design-review-facilitator`](../06-design-review/) (Ch 6) for a design review with security sign-off.
- [`ethics-sounding-board`](../15-ethics/) (Ch 15) for data-use and disclosure dilemmas.

## Manager's Aid
The book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) holds its supporting spreadsheets. Hands-on secure-coding practice belongs to the TPSD companion repo; this companion stays at the governance level.
