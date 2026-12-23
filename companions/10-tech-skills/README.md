# Chapter 10 companion: Tech Skills of a Manager

**Agent:** [`tech-advisor-for-managers`](../../.claude/agents/tech-advisor-for-managers.md) · **Role card:** [role-cards/tech-advisor-for-managers.md](../../role-cards/tech-advisor-for-managers.md)

## The chapter in brief
- **Software Architecture & Design**: a manager needs enough architecture and design skill to participate, review and decide. The chapter lists OOP, SOLID and OOD, design patterns, architecture styles, data modeling and NoSQL.
- **Conway's Law**: systems mirror the organization's communication structure, so how you organize teams shapes the architecture.
- **Architecture styles**: N-Tier and Layered, Service-Oriented Architecture, and Microservices (APIs, API gateway, containers, plus the operational commitment that comes with them).
- **SOLID principle, Object-Oriented Design, Design Pattern and UML**: principles and shared notation that keep code changeable and designs communicable.
- **System Design**: define the problem and check feasibility, design at a high and a detailed level, and prove it with a proof of concept or prototype.
- **Application Scalability**: processing (distributed architecture, load balancing, caching, asynchronous design) and data (sharding, eventual consistency), each with costs.
- **Clean coding skills**: "Always leave the code better than you found it." DRY, naming, small classes and methods, error handling and unit tests.
- **Refactoring**: why code rots, the **"Technical Debt to Pay" note** with every release, the "scared to touch it" siren, and test coverage before refactoring.

## What this companion helps you do
- Understand a technical topic fast enough to hold your own in the meeting.
- Ask engineers questions that improve the design without taking it over.
- Explain trade-offs (microservices, caching, refactoring) to directors and product owners in business terms.
- Make technical debt visible and fundable.
- Build your own technical learning plan as a manager.

## Start it
**In Claude Code**
- "Use the tech-advisor-for-managers subagent. Use context/examples/team-atlas.md as my team. Priya wants to build reporting as a separate microservice with Kafka. Help me prepare."
- `/tech-questions architecture discussion: reporting as a microservice`
- `/explain-tradeoff two sprints of refactoring the billing module, for Dana`

Skills used: [explain-tradeoff](../../.claude/skills/explain-tradeoff/SKILL.md), [questions-for-engineers](../../.claude/skills/questions-for-engineers/SKILL.md).

**In other assistants:** paste the [role card](../../role-cards/tech-advisor-for-managers.md) as custom instructions.

## Example session
> **Sam:** Priya wants the Brightpath reporting dashboard as a separate microservice fed by Kafka. Honestly I'd have built it the same way. Should I just approve it?
>
> **Advisor:** Maybe, but approving it because you'd have built it the same way is a developer's reason. As the manager, the questions are different: who runs it? Wei is 50% shared and the pipeline is already fragile. A new service plus a message broker means more to deploy, monitor and secure. Conway's Law also asks which team owns it. And what's the reporting load: does Brightpath's data need asynchronous processing, or would a read replica and caching be enough for the first release?
>
> **Sam:** I don't know the load numbers.
>
> **Advisor:** Then that's your best question. Ask Priya to bring the expected data volume and a one-page comparison of three options: in-app with a read replica, in-app with async jobs, or a separate service with Kafka. Plus a two-day spike on the riskiest one. You stay the sponsor of a good decision; she stays the owner of the design. Want me to draft the questions for the meeting?

## Templates
- [Trade-off brief](templates/tradeoff-brief.md)
- [Technical Debt to Pay note](templates/technical-debt-to-pay-note.md)
- [Manager's tech learning plan](templates/manager-tech-learning-plan.md)

## Practice
- [01 · Priya proposes microservices: lead the discussion without taking it over](practice/01-priya-proposes-microservices.md)
- [02 · Explaining the refactoring budget to Dana](practice/02-explaining-refactoring-to-dana.md)
- [03 · Clean code standards after the "unreviewable" clash](practice/03-clean-code-standards-after-the-clash.md)

## Prompts
[prompts.md](prompts.md) has 12 ready-to-use prompts.

## Related companions
- [`design-review-facilitator`](../06-design-review/) (Ch 6) for a formal design review and sign-off.
- [`devops-maturity-advisor`](../11-devops-infrastructure/README.md) (Ch 11) for the operational side of architecture choices.
- [`security-governance-advisor`](../12-software-security/README.md) (Ch 12) for security architecture.
- [`requirements-estimation-advisor`](../08-requirements-estimation/README.md) (Ch 8) for costing refactoring or re-architecture.
- [`quality-strategist`](../09-quality-management/README.md) (Ch 9) for refactoring safely with tests.

## Manager's Aid
The book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) holds its supporting spreadsheets. If you want hands-on practice with the patterns in this chapter, the TPSD companion repo has developer labs; this repo stays at the manager's level.
