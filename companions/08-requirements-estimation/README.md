# Chapter 8 companion: Software Requirement Management

**Agent:** [`requirements-estimation-advisor`](../../.claude/agents/requirements-estimation-advisor.md) · **Role card:** [role-cards/requirements-estimation-advisor.md](../../role-cards/requirements-estimation-advisor.md)

## The chapter in brief
- **Requirement Management and Requirement Analysis**: requirements must be gathered, analyzed and tracked to implementation. Analysis also defines the boundary: what the software *won't* do. Undocumented requirements "wreak havoc" at delivery.
- **Object-Oriented Analysis, Use Case and User Story**: use cases are the most structured form; user stories are the Agile default, tested against INVEST.
- **Triangulation in software requirements**: test a questionable requirement against the Project Business Objective, the Minimum Viable Product and the Total Cost of Ownership, then find the true business need behind it. There is no cost-free feature.
- **Software Cost Estimation**: the ballpark trap, where a rough figure quietly becomes a commitment.
- **The cone of uncertainty**: early estimates can't be more accurate than the cone allows, "only luckier". Be honest, attach variability, and actively make the unknowns known.
- **Standard estimation models and methods**: LOC, COCOMO, Function Point Analysis, Use Case Points, User Story Points, the Delphi Method, heuristic (top-down and bottom-up) and homegrown models, each with strengths and limits.
- **Choose the right Estimation Model**: use the author's matrix as a starting point, try two or three methods, and treat a gap above 10–20% as a warning.
- **Software estimation best practices**: ranges, best and worst cases, confidence levels, bottom-up granularity, documented assumptions, scope options and revisiting estimates after delivery.

## What this companion helps you do
- Challenge a requirement respectfully, with evidence instead of opinion.
- Pick estimation methods that fit your project, and run a Delphi round with your team.
- Turn the result into a range, a confidence level and scope options that sponsors can decide on.
- Hold your ground when someone wants "just a ballpark", without being difficult.

## Start it
**In Claude Code**
- "Use the requirements-estimation-advisor subagent. Use context/examples/team-atlas.md as my team. Jordan wants an estimate for SSO plus reporting by Friday."
- `/triangulate Brightpath wants 40 custom report exports in the dashboard`
- `/estimate-review SSO plus reporting dashboard for Brightpath, due end of next quarter`

Skills used: [requirement-triangulation](../../.claude/skills/requirement-triangulation/SKILL.md), [estimation-approach](../../.claude/skills/estimation-approach/SKILL.md), [estimate-communication](../../.claude/skills/estimate-communication/SKILL.md).

**In ChatGPT, Gemini, Copilot or similar:** paste the [role card](../../role-cards/requirements-estimation-advisor.md) as custom instructions, then describe your situation.

## Example session
> **Sam:** Jordan needs an SSO-plus-reporting estimate by Friday. I was going to just say "about six weeks" from my gut.
>
> **Advisor:** Your gut is a legitimate input (the book defends estimation by analogy), but a single number this early is the ballpark trap: it'll become a commitment. Where are we in the cone? Do we have stories for both features, or just the two headlines?
>
> **Sam:** Just headlines. Brightpath's SSO provider isn't even confirmed.
>
> **Advisor:** Then we're at the wide end. Here's a plan that still meets Friday: (1) Tuesday, a 90-minute Delphi round with Priya, Lena, Aisha and Wei. Independent best and worst cases, then discuss the spread. (2) Cross-check with a quick bottom-up from Sprint history. (3) Friday, give Jordan a range with confidence, two scope options (SSO plus a fixed-report dashboard vs SSO plus a configurable one), and the date you'll narrow it: after the SSO spike. Want me to draft the briefing for the Delphi round?

## Templates
- [Requirement triangulation card](templates/requirement-triangulation-card.md)
- [Estimate worksheet](templates/estimate-worksheet.md): models, Delphi rounds, scenarios and assumptions
- [Estimate presentation](templates/estimate-presentation.md): a one-page stakeholder brief

## Practice
- [01 · "By Friday": Jordan's SSO-plus-reporting estimate](practice/01-jordan-by-friday.md)
- [02 · Questioning the dashboard requirement](practice/02-questioning-the-dashboard-requirement.md)
- [03 · Facilitating a Delphi round when the senior voice anchors](practice/03-delphi-round-anchoring.md)

## Prompts
[prompts.md](prompts.md) has 12 ready-to-use prompts.

## Related companions
- [`scrum-health-coach`](../07-agile-scrum/) (Ch 7) for sprint-level sizing and velocity.
- [`project-management-companion`](../04-project-management/) (Ch 4) for turning the estimate into a plan and change control.
- [`quality-strategist`](../09-quality-management/README.md) (Ch 9) for the testing share of the estimate.
- [`tech-advisor-for-managers`](../10-tech-skills/README.md) (Ch 10) when architecture unknowns keep the cone wide.
- [`manager-ops-partner`](../01-software-development-manager/) (Ch 1) for budget and contractor implications.

## Manager's Aid
The book's companion spreadsheet [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx) turns effort into cost. For FPA and Use Case Point arithmetic, use the calculators in `labs/ch10-estimation` of the TPSD companion repo.

> 🆕 Beyond the book: you can ask an AI assistant to list hidden assumptions in a requirement or draft a candidate story breakdown before the Delphi round. Treat it as one more expert opinion. The team still sizes the work.
