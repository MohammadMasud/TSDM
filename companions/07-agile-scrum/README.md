# Chapter 7 companion: Deep Dive into Agile Scrum

**Agent:** `scrum-health-coach` · **Role card:** [role-cards/scrum-health-coach.md](../../role-cards/scrum-health-coach.md)
**Skills:** `scrum-health-check`, `retro-facilitation` · **Commands:** `/scrum-health`, `/retro`

## The chapter in brief
- **The "why" behind Scrum.** Teams often use Scrum's tools without appreciating the philosophy, so they never realize its promise. Scrum is "easy to understand but difficult to master" and demands a behavioral change from everyone (Figure 12, *SCRUM Framework*).
- **People and team building.** Developers are the engine and wear several hats (analyst, QA, DevOps). Hire for brevity and clarity, breadth with one deep specialty, lifelong learning, curiosity and balance. Shorten the storming and norming stages with a North Star goal.
- **Scrum team roles.** The PO owns the product backlog, not the team, and is the single decision point for the product. The SM is a servant leader protecting the team; litmus test: can the SM take two weeks off without hurting velocity? Developers are the heart and soul; litmus test: do they pull tasks rather than get assigned them?
- **Scrum artifacts.** User stories (what, not how, with acceptance criteria). Tasks (≤ 4 hours desirable, > 8 must split; about 80% created in planning, under 20% added mid-sprint). Product backlog (2–3 sprints of ready stories). Sprint backlog (owned by the team; PO additions only by exception, with developer agreement and a trade-off). DoR and DoD (the team's two contracts). Burndown (visual and public). Velocity (the number one empirical data point, for forecasting).
- **Scrum cadence.** "Burn down the sprint backlog, not the team." Sprints of 2–4 weeks. Whole-team backlog grooming. Sprint planning that fills the task board (about 4 hours for 2 weeks). A 15-minute daily scrum that is daily planning, not status. A sprint review for all stakeholders. A retrospective that keeps, stops, and tries the top 3 experiments.
- **Scrum prerequisites.** CI/CD is the foundation, along with a supportive culture with executive sponsorship, and respect (people are not fungible). Without them, consider another methodology.
- **The myth of architecture in Scrum.** Build minimal, costly-to-change architectural components early as working software, refactor code and architecture, review architecture in sprints and before release, and use an Architectural Review Group across multiple teams.

## What this companion helps you do
- Diagnose your team's Scrum health with the book's litmus tests instead of gut feeling.
- Read a velocity trend properly, and push back on velocity targets.
- Handle a PO who adds work mid-sprint, as a partner.
- Write a DoR and DoD the team will actually use.
- Run retros that end in a few experiments people actually try.

## Start it
**In Claude Code**
- "Use the scrum-health-coach subagent. Use context/examples/team-atlas.md as my team. Velocity went 34, 31, 36, 22, 28, 25. What's going on?"
- `/scrum-health Velocity 34, 31, 36, 22, 28, 25; PO adds work mid-sprint; testing squeezed`
- `/retro Sprint 14, after two production incidents; tension between a senior and a junior dev; one remote member`

**In other tools**
Paste [the role card](../../role-cards/scrum-health-coach.md) as custom instructions, then use the prompts in [prompts.md](prompts.md).

## Example session
> **Sam:** /scrum-health Velocity was 34, 31, 36, 22, 28, 25. My director wants to set a target of 35.
>
> **Coach:** Let's read the trend before reacting. The average is about 29; the first three sprints averaged about 34 and the last three about 25, a drop of roughly a quarter, with a sharp break at sprint 4. A break like that usually has an event behind it. What changed around sprint 4: people, capacity, priorities?
>
> **Sam:** The previous manager left, and Wei went to 50% on our team.
>
> **Coach:** So part of the drop is capacity, not performance. Three more questions, each linked to a litmus test in Chapter 7: How many tasks get created after sprint planning (the healthy threshold is under 20%)? How many sprints of ready stories are in the backlog (healthy is 2–3)? And does anything get added to the sprint without a trade-off?
>
> **Sam:** Jordan adds urgent items most sprints, and grooming keeps getting cancelled.
>
> **Coach:** Then a likely chain is: velocity down ← committed stories displaced by mid-sprint additions, and stories entering the sprint under-groomed ← no trade-off rule with the PO and no protected grooming time. On the target: I'd advise against it. Velocity targets tend to inflate points and hide quality debt, and you already have two incidents from rushed releases. Better to offer Dana predictability (committed vs completed), ready-backlog depth and escaped defects. Want me to draft three experiments the SM can bring to the next retro?

## Templates
- [Scrum health scorecard](templates/scrum-health-scorecard.md)
- [Definition of Ready (starter)](templates/definition-of-ready.md)
- [Definition of Done (starter)](templates/definition-of-done.md)
- [Retro formats and facilitation plan](templates/retro-formats.md)
- [Sprint planning checklist](templates/sprint-planning-checklist.md)

## Practice
- [1. Team Atlas's falling velocity](practice/01-team-atlas-falling-velocity.md)
- [2. The PO adds work mid-sprint (again)](practice/02-po-adds-work-mid-sprint.md)
- [3. Facilitating the retro after two incidents](practice/03-retro-after-the-incidents.md)

## Related companions
- [Methodology Advisor (Ch 5)](../05-methodologies/README.md): whether Scrum is the right choice, and scaling it.
- [Design Review Facilitator (Ch 6)](../06-design-review/README.md): architecture and design reviews within sprints.
- [Project Management Companion (Ch 4)](../04-project-management/README.md): project status, scope change and lessons learned.
- [`requirements-estimation-advisor`](../08-requirements-estimation/) (Ch 8): story splitting and estimation.
- [`quality-strategist`](../09-quality-management/) (Ch 9): when testing gets squeezed.
- [`devops-maturity-advisor`](../11-devops-infrastructure/) (Ch 11): CI/CD, Scrum's foundation.
- [`people-skills-sparring-partner`](../03-people-skills/) (Ch 3): the individual conversations a health check uncovers.

## Manager's Aid
From the book's free repo, [SoftwareDevelopmentManager](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager):
- [Team Maturity Status.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Team%20Maturity%20Status.xlsx): track team maturity alongside the Scrum health scorecard.
- [Capacity Planning and Project Allocations.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx): check capacity changes before interpreting velocity.
