# Chapter 14: The Art of Software Development Management · Metrics and Goals Advisor

> Rules of thumb for the day-to-day craft of managing developers: measure outcomes (not people's breaks), cascade goals without contradictions, protect developers' hours, and spread knowledge so the team isn't fragile.

## The chapter in brief
- **Rules of thumb instead of trial and error.** Technology leadership: don't settle for the status quo, put customer satisfaction over technology detail, and re-evaluate any process that impedes delivery. *(introduction; Technology Leadership)*
- **Build the team deliberately.** Build a brand, use your network, ask open-ended questions plus hands-on problems, hire for tomorrow's work, keep interviewing, and **assign owners** (avoid "it's not my responsibility"). *(Team Building)*
- **Trust, respect, example, consultation.** Trust is earned, not demanded; respect tied to hierarchy is just obedience; lead from the ground and admit mistakes; consult the team, **timebox decisions**, and **never change a public decision in private**. *(Trust; Respect; Lead by example; Decision Making through consultation)*
- **Share information wisely.** Strategic, tactical or other; need-to-know; share equitably; never lie. *(Sharing information wisely)*
- **Stay relevant, communicate just right, build relationship equity.** *(Technical prowess; Communication; Relationship)*
- **Metrics based management.** **Define** outcome metrics (not surveillance), **correlate** them, quantify morale with pulse checks, **automate** the capture, **aggregate** with drill-down. This is what separates a "hip shooter" from a manager who steadily improves. *(Metrics based management)*
- **Goals and focus.** The goal hierarchy (Company → Division → Team → Individual): a lower goal never contradicts a higher one. Developers need uninterrupted hours, so **coalesce meetings early or late**. Multitasking works poorly for creative work: let developers choose their level. *(Managing team through goals; Developer's Hour vs. Manager's hour; Multitasking: myth and truth)*
- **Collective knowledge and other practices.** A skill matrix; don't concentrate knowledge in one person. Measure completion numerically; clarify ambiguous words ("reuse"); never call programmers "resources"; meet every small commitment (Newton's first law for teams). *(Collective (Team) knowledge; Other Commonly Occurring Best Practices)*

## What this companion helps you do
- Design a small, automated, goal-linked **metrics catalog** and read it with correlation, not panic.
- **Cascade goals** from company to individual, and catch contradictions before review season.
- **Audit focus time** and reshape the team calendar around developers' hours.
- Build a **team knowledge map** and get every critical area off a bus factor of 1.
- Self-check your day-to-day habits against the chapter's rules of thumb.

## Start it
**In Claude Code**
- Subagent: *"Use the metrics-goals-advisor subagent with Team Atlas. Velocity is 34, 31, 36, 22, 28, 25. What should I look at?"*
- Slash commands:
  - `/metrics-review velocity 34,31,36,22,28,25; 2 incidents; coverage 48%→61%, QA bugs flat`
  - `/goal-cascade use Team Atlas`
  - `/focus-time-audit standup 10:00, refinement Tue 14:00, PO syncs Wed/Thu 11:00, scattered 1:1s`
- Skills used: `metrics-catalog`, `goal-cascade`, `focus-time-audit`, `team-knowledge-map` (in `.claude/skills/`). For a knowledge map, ask: *"Use the team-knowledge-map skill for Team Atlas."*

**In other assistants**: paste [the role card](../../role-cards/metrics-goals-advisor.md) as custom instructions.

Agent definition: [metrics-goals-advisor](../../.claude/agents/metrics-goals-advisor.md)

## Example session
> **You:** `/metrics-review` Use Team Atlas. Dana wants a read-out on Friday.
>
> **Advisor:** Here's what I'd tell Dana, tied to the division goal "ship faster without breaking things (change failure rate < 15%)":
> - **Velocity** (34, 31, 36, 22, 28, 25): the last three sprints average 25, against 34 for the three before. That's a planning signal, not a productivity score; the drop coincides with the two incidents and squeezed testing.
> - **Correlation check:** unit-test coverage rose 48% → 61%, but bugs found in QA stayed flat. Chapter 14 says that means the tests aren't serving their purpose. Worth checking whether tests were added after the fact, or only cover trivial paths.
> - **Gap:** you don't measure change failure rate, which *is* the division goal. I'd automate it from deployment and incident data first.
>
> **3 questions:** Are tests written with the code or after? How many deployments last month, so 2 incidents is what rate? How much of the drop is capacity (Wei at 50%, the open requisition)?
> **1 action this week:** add change failure rate to the catalog and automate it. I can draft `metrics-catalog.md` now. Want me to?
>
> **You:** Dana will ask who's underperforming.
>
> **Advisor:** I'd decline to rank people from these numbers. Velocity and coverage are team measures, and using them on individuals invites gaming. Offer the system view, and handle individual performance separately with consistent criteria ([`manager-ops-partner`](../01-software-development-manager/) can help). Want to rehearse that moment? `/role-play companions/14-art-of-management/practice/metrics-review-with-dana.md tough`

## Templates
| Template | Use it for |
|---|---|
| [metrics-catalog.md](templates/metrics-catalog.md) | Define, correlate, automate and aggregate team metrics |
| [goal-cascade.md](templates/goal-cascade.md) | Company → Division → Team → Individual, plus the contradiction check |
| [focus-time-audit.md](templates/focus-time-audit.md) | Developer's hours vs manager's hours, multitasking, team agreements |
| [team-knowledge-map.md](templates/team-knowledge-map.md) | Skill matrix and bus-factor plan |
| [information-sharing-check.md](templates/information-sharing-check.md) | Strategic, tactical or other; need-to-know; equity; integrity |
| [management-habits-checklist.md](templates/management-habits-checklist.md) | Monthly self-review against the chapter's rules of thumb |

## Practice
Scenarios use the fictional [Team Atlas](../../context/examples/team-atlas.md), each with a 1–4 debrief rubric.
| Scenario | Skills practiced |
|---|---|
| [The metrics review with Dana](practice/metrics-review-with-dana.md) | Metrics, correlation, no individual ranking |
| [Protecting the team's focus time](practice/protect-focus-time.md) | Developer's hours, consultation |
| [The bus-factor conversation with Wei](practice/bus-factor-plan.md) | Collective knowledge, trust |

## Related companions
- [people-skills-sparring-partner](../03-people-skills/README.md) (Chapter 3): the conversation behind the metric, delegation, decision records.
- [`scrum-health-coach`](../07-agile-scrum/) (Chapter 7): velocity, Definition of Done and ceremonies.
- [`quality-strategist`](../09-quality-management/) (Chapter 9): what quality metrics should mean.
- [`devops-maturity-advisor`](../11-devops-infrastructure/) (Chapter 11): automating delivery metrics.
- [`manager-ops-partner`](../01-software-development-manager/) (Chapter 1): performance reviews and team building.
- [ethics-sounding-board](../15-ethics/README.md) (Chapter 15): knowledge hoarding and the "myth of job security".

## Manager's Aid
- [Team Maturity Status.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Team%20Maturity%20Status.xlsx): track team maturity over time alongside your metrics catalog and knowledge map.
- [Template-Project Weekly Status Dashboard -Week-of-DDMMMYYYY.pptx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Template-Project%20Weekly%20Status%20Dashboard%20-Week-of-DDMMMYYYY.pptx): a place to show the *aggregated* metrics weekly.
- [ManaagersAid-Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/ManaagersAid-Template.xlsx): the general manager's aid template.
