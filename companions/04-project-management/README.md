# Chapter 4 companion: Software Project Management

**Agent:** `project-management-companion` · **Role card:** [role-cards/project-management-companion.md](../../role-cards/project-management-companion.md)
**Skills:** `project-charter`, `raid-log`, `weekly-status-report`, `project-closure` · **Commands:** `/project-charter`, `/weekly-status`, `/raid-log`, `/project-closure`

## The chapter in brief
- **You need project management even if you aren't a PM.** A project is temporary work with a beginning, an end and an agreed goal, and most software is built that way. You don't need PMP certification or all 47 PMI processes, but you must understand enough to manage your people and partner with a Project Manager (*Why is Project Management absolutely critical to be a Development Manager?*).
- **Two halves, intertwined (Figure 5).** *Project-oriented management* (initiation, planning, execution, monitoring and controlling, closure) wraps *product-oriented management* (the SDLC: analysis, design, construction, testing, implementation). You can't succeed at one without the other.
- **Project Initiation.** Always write a Project Charter, even as an email: business value, budget, duration, expected outcome, approval. Define the scope of the *project's deliverables*, not the product. Know your stakeholders, including the ones who might want you to fail.
- **Project Planning.** The project management plan covers the timeline (milestones, critical path), the WBS or product backlog, a risk register with owners and responses (avoid, transfer, handle head on), a simple written change management plan, and a communication plan (status artifact and frequency, risk communication, channels, escalation).
- **Execution, monitoring and controlling.** Kick off the development team (not the same as the project team). Then monitor everything: risks, scope, cost, quality, and above all team health. One-on-ones tell you more than a status slide. Keep a predictable routine, and "weather forecast" using micro and macro factors.
- **Project Closure.** Close with due diligence (regulatory items, vendor agreements, dismantling the team, and finding developers their next work), then run a project-level Lessons Learned and store it where future managers can find it.
- **Product-oriented management.** Analysis covers functional and non-functional requirements. Design uses agile design and design review. Construction uses code review. Testing is quality management. Implementation needs a support plan and automated monitoring. Whatever the SDLC, use CI/CD.

## What this companion helps you do
- Draft a charter in 20 minutes, in email or template form, without inventing numbers.
- Build and maintain a RAID log where every risk has an owner and a response.
- Write an honest weekly RAG status that matches the book's weekly status deck, and make your asks yes/no-able.
- Handle scope changes with a lightweight change request instead of a hallway "yes".
- Close a project properly and turn lessons learned into real changes.

## Start it
**In Claude Code**
- "Use the project-management-companion subagent. Use context/examples/team-atlas.md as my team. Help me charter the Brightpath SSO and reporting project."
- `/project-charter Brightpath SSO + reporting dashboard, due end of next quarter`
- `/weekly-status Brightpath project, week 4. Notes: <paste notes or tracker export>`
- `/raid-log Brightpath project` (or paste an existing log to review it)
- `/project-closure Brightpath phase 1, SSO shipped, reporting moves to phase 2`

**In other tools (ChatGPT, Gemini, Copilot and similar)**
Paste [the role card](../../role-cards/project-management-companion.md) as custom instructions, then use the prompts in [prompts.md](prompts.md).

## Example session
> **Sam:** /weekly-status Brightpath project. Velocity 25 last sprint, budget $120K over because of contractors, SSO design still unreviewed, demo went well. Last week I said green.
>
> **Companion:** Thanks, that's a clear picture. Before I propose colors, two questions: has the SSO milestone date moved in anyone's forecast, and is the contractor overrun inside this project's budget or the team's annual budget?
>
> **Sam:** Team's annual budget. SSO date hasn't officially moved, but Priya thinks it will slip two weeks if we review the design first.
>
> **Companion:** Then here's my proposal. **Schedule: Amber.** The SSO milestone is at risk; the recovery plan is a design review this sprint, which protects the date more than skipping it would. **Budget: Amber**, as a team-level issue noted for context, with the plan Dana asked for linked. **Quality: Amber**, given last month's two incidents and squeezed testing. **Scope: Green. Team: Amber** (velocity trending down from 34 to 25; cause under investigation). That makes **overall Amber**. I know last week was green. Here's a line to explain the change: "We've learned more this week. Here's what we're doing about it, and here's what we need from you." Your ask could be: "Approve a 3-day design review for SSO in Sprint 14, accepting a possible one-week shift in the SSO milestone." Do these colors match what you believe?

## Templates
- [Project charter](templates/project-charter.md)
- [Project management plan outline](templates/project-plan-outline.md)
- [RAID log](templates/raid-log.md)
- [Change request](templates/change-request.md)
- [Weekly status (RAG)](templates/weekly-status-rag.md)
- [Closure report and lessons learned](templates/closure-report-lessons-learned.md)

## Practice
- [1. Defending the Brightpath charter with your director](practice/01-brightpath-charter-review.md)
- [2. The status report you're tempted to color green](practice/02-honest-status-report.md)
- [3. "Brightpath also needs CSV exports, same date"](practice/03-mid-project-scope-change.md)

## Related companions
- [Methodology Advisor (Ch 5)](../05-methodologies/README.md): choosing the SDLC behind the project.
- [Design Review Facilitator (Ch 6)](../06-design-review/README.md): getting the design reviewed before build.
- [Scrum Health Coach (Ch 7)](../07-agile-scrum/README.md): sprint-level problems such as velocity and mid-sprint changes.
- [`requirements-estimation-advisor`](../08-requirements-estimation/) (Ch 8): estimates and the cone of uncertainty.
- [`manager-ops-partner`](../01-software-development-manager/) (Ch 1): budget, forecast and capacity.
- [`quality-strategist`](../09-quality-management/) (Ch 9) and [`delivery-lifecycle-advisor`](../13-art-of-software-development/) (Ch 13): test strategy and release readiness.

## Manager's Aid
From the book's free repo, [SoftwareDevelopmentManager](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager):
- [Template-Project Weekly Status Dashboard -Week-of-DDMMMYYYY.pptx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Template-Project%20Weekly%20Status%20Dashboard%20-Week-of-DDMMMYYYY.pptx): the deck the `weekly-status-report` skill is aligned with.
- [Capacity Planning and Project Allocations.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx): for the resource section of the project plan.
- [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx): for the charter's budget section.
