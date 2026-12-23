# Chapter 1 companion: Software Development Manager (`manager-ops-partner`)

*From* Transitioning into a Software Development Manager *(Mohammad Masud), Chapter 1, pp. 28–44.*

## The chapter in brief
- **Spectrum of Manager's role.** Depending on your career stage and organization, you may own anything from hiring to firing. Hiring is usually learned gradually: you start as a panelist while a senior manager leads.
- **Hiring management and hiring steps.**
  - Track your direct reports' allocations visually, and forecast demand at least a quarter ahead with a buffer. Respect HR's process and norms.
  - Build a diverse panel with Talent Acquisition. Use objective statuses (Strongly Yes, Yes, No, Strongly No) and questions on Technology, Behavioral, Communication and Culture fit.
  - Roll up the feedback with a quick call, and decide on the criteria you set up front. Then welcome the new hire with a 30-60-90-day plan.
- **Budgeting and Forecasting.** You either manage a given budget, or forecast the budget you need.
  - Itemize **direct costs** granularly, and track **indirect costs** at a high level.
  - Present resourcing scenarios to senior management.
  - Include an explicit rainy-day contingency of about **10%**, even if it's the first thing to be cut.
- **Creating Team and Building team.** A *team* shares a goal, and one member's success or failure affects the outcome. Define the goals first, then derive the skills and composition. The book's example: Tech Lead 1, Full-Stack 3, SQA 2, BA 1, UX 1, DevOps 1, PM or Scrum Master 0.5, PO 1.
- **Stages in Building a Team.** The stages are Forming, Storming, Norming, Performing and Adjourning. Shorten Storming and Norming by getting the team building working software toward a concrete milestone, not by holding open-ended "cultural acclimation".
- **Managing the SDLC.** Know the trade-offs of the different methodologies. Chapters 5 and 7 go deeper.
- **Performance Management** is the largest part of a manager's canvas.
  - Start with a strengths self-assessment across Technical, People, Organization and Managerial skills plus Career goals. Turn it into a SMART career development plan, and review it while keeping the baseline history. Tie rewards explicitly to achievement.
  - Team performance behaves "like a vector": one demotivated member can drag a team down far more than one motivated member lifts it. Track timeliness and quality, NPS, conflicts and trust-based collaboration.
- **Reward and Recognition, and Firing Management.**
  - Rewards: use transparent, feedback-based recognition, public or private to suit the person, plus peer nomination (for example, gamified points).
  - Firing: it's costly and legally risky, and often "a bug in hiring". Follow company policy, aim for improvement rather than termination, document everything, and decide decisively with HR.

## What this companion helps you do
- Turn allocations and a quarter-ahead forecast into a hiring case.
- Design an interview loop, an objective scorecard and a panel roll-up.
- Plan a new hire's first 30, 60 and 90 days.
- Build an itemized budget with scenarios and contingency, and prepare an overrun recovery plan.
- Define team goals and composition, assess the team's stage, and set team performance metrics.
- Run strengths self-assessments, write SMART career plans, prepare reviews and design recognition.
- Prepare, with HR, for a performance-improvement process or a separation. The companion organizes; it never decides.

> 🆕 Beyond the book: The companion can act as a drafting partner, turning a forecast into a requisition justification, a scorecard into interviewer briefing notes, or check-in notes into SMART goal updates. You review and own every people artifact. An AI never scores real candidates or employees.

## Start it
**In Claude Code**
- Subagent: *"Use the manager-ops-partner subagent with context/examples/team-atlas.md as my team. Help me design the interview loop for our open backend role."*
- Slash commands:
  - `/hiring-scorecard backend developer, mid-level`
  - `/onboarding-plan new backend developer starting in 3 weeks`
  - `/budget-review we're $120K over forecast on contractors`
  - `/performance-review-prep Dev B, annual review in 6 weeks`
  - `/career-plan junior frontend developer who wants to grow toward senior`
- Skills used: `hiring-plan-and-scorecard`, `budget-and-forecast`, `team-building-stages`, `performance-and-career-plan` and `separation-checklist`.

**In ChatGPT, Gemini, Copilot or similar:** paste the [role card](../../role-cards/manager-ops-partner.md) as custom instructions, then use the prompts in [prompts.md](prompts.md).

## Example session (Team Atlas)
> **Sam:** Dana wants a plan for the $120K overrun by tomorrow. Where do I start?
>
> **Manager Ops Partner:** Let's lead with the number, the cause and the plan. First, a quick check. Is the whole $120K from contractors, or are other lines drifting too? And are you comfortable working with role-level rates rather than anyone's actual pay?
>
> **Sam:** It's all contractors. We added a second one for SSO, and the first was extended because the backend req opened late.
>
> **Manager Ops Partner:** Then the root cause is structural. The contractors are covering a hiring gap. Here are three recovery options, using `itemized-budget.md`:
> 1. Fast-track the backend hire and overlap it with contractor A for a month, saving about $48K.
> 2. End contractor B two months early after a planned handover, saving about $32K.
> 3. Switch off non-production AWS environments outside working hours, saving about $15K.
>
> That recovers about $95K. The remaining $25K could come from the 10% contingency. The book's point is that the contingency exists for exactly this, and naming it shows Dana you're managing deliberately. I'd advise against cutting training, because it underpins the career plans due before reviews. Do you want a 5-sentence opener, and a rehearsal with me playing Dana?

## Templates
| Template | Use it to |
|---|---|
| [allocation-and-demand-forecast.md](templates/allocation-and-demand-forecast.md) | Track allocations and forecast a quarter ahead with a buffer |
| [interview-loop-plan.md](templates/interview-loop-plan.md) | Design the panel and stages with Talent Acquisition |
| [interview-scorecard.md](templates/interview-scorecard.md) | Score objectively: Technology, Behavioral, Communication, Culture fit |
| [panel-feedback-rollup.md](templates/panel-feedback-rollup.md) | Roll up statuses and record the decision |
| [30-60-90-onboarding-plan.md](templates/30-60-90-onboarding-plan.md) | Welcome a new hire and set check-ins |
| [itemized-budget.md](templates/itemized-budget.md) | Itemize direct and indirect costs, contingency and scenarios |
| [budget-variance-plan.md](templates/budget-variance-plan.md) | Explain an overrun and propose a recovery |
| [team-goals-and-composition.md](templates/team-goals-and-composition.md) | Turn goals into skills and roles |
| [team-stage-assessment.md](templates/team-stage-assessment.md) | Diagnose Forming through Adjourning, and pick the next milestone |
| [team-performance-scorecard.md](templates/team-performance-scorecard.md) | Track team metrics and the team pulse |
| [strengths-self-assessment.md](templates/strengths-self-assessment.md) | Self-assess, then manager review, across the five categories |
| [career-development-plan.md](templates/career-development-plan.md) | Write SMART goals with a review and change log |
| [performance-review-prep.md](templates/performance-review-prep.md) | Gather evidence and link reward to achievement |
| [reward-and-recognition-menu.md](templates/reward-and-recognition-menu.md) | Choose fitting rewards and set up peer recognition |
| [separation-checklist.md](templates/separation-checklist.md) | Prepare, with HR, for a performance-improvement process or a separation |

## Practice
1. [Design the backend hiring loop](practice/01-design-the-backend-hiring-loop.md): negotiate a loop with a Talent Acquisition partner.
2. [The $120K budget overrun conversation with Dana](practice/02-budget-overrun-conversation-with-dana.md): present the number, the cause and the plan.
3. [Marcus's performance dip: a check-in first, not a PIP](practice/03-marcus-performance-check-in.md): use facts, listen, and agree on expectations.
4. [Storming after the code review](practice/04-storming-after-the-code-review.md): diagnose the stage and steer toward working software.

Say **"debrief"** to end a role-play and get scored against the rubric.

## Related companions
- [Introduction: `transition-coach`](../00-intro-transition/README.md): readiness and your first 90 days.
- [Ch 2: `leadership-advisor`](../02-manager-as-leader/README.md): technology roadmap and workforce realignment.
- [`people-skills-sparring-partner`](../03-people-skills/) (Ch 3): rehearse the feedback, conflict, motivation or termination conversation.
- [`project-management-companion`](../04-project-management/) (Ch 4): project cost estimation and status.
- [`methodology-advisor`](../05-methodologies/) (Ch 5) and [`scrum-health-coach`](../07-agile-scrum/) (Ch 7): Managing the SDLC.
- [`metrics-goals-advisor`](../14-art-of-management/) (Ch 14): deeper team metrics and goals.

## Manager's Aid
The book's companion spreadsheets in [TransitioningSoftwareDevelopment/SoftwareDevelopmentManager](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager):
- [Capacity Planning and Project Allocations.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx) and [Capacity Planning - Alternate Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20-%20Alternate%20Template.xlsx): allocations and demand.
- [Project Cost Estimation Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx): itemized costing.
- [9-Box-PerformanceAnalysis.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/9-Box-PerformanceAnalysis.xlsx): performance vs. potential calibration.
- [Team Maturity Status.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Team%20Maturity%20Status.xlsx): team stage and maturity.
- [ManaagersAid-Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/ManaagersAid-Template.xlsx): the general Manager's Aid workbook. The book mentions a 30-60-90-day template, which may be in this workbook.

> Privacy: use role labels and role-level rates. See [PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md). For practice, use the fictional [Team Atlas](../../context/examples/team-atlas.md).
