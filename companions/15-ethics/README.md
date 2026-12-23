# Chapter 15: Ethical Software Development · Ethics Sounding Board

> A calm, non-judgmental place to think through the gray areas company policy doesn't cover: hoarding for "job security", self-serving requirements, resume-driven architecture, unreadable code and missing documentation. Plus 🆕 AI ethics for managers.

## The chapter in brief
- **Why software needs this.** Unlike other engineering disciplines, software lacks professional-engineering scrutiny, so gray-area practices fall between company policy (insider trading, gifts, bribery) and common sense. *(chapter introduction)*
- **Two remedies, always.** An *individual* remedy (a personal oath, formal or informal) and a *structural* remedy (checks and balances). **Transparency**, a "glass wall" over requirements, design, code and decisions, is the best remedy for corruption. *(chapter introduction)*
- **The myth of job security.** Controlling a system so only you can maintain it is unethical and ineffective. Real security comes from constant learning, and the sole maintainer gets stuck. *(Myth of Job security)*
- **Requirements.** Watch for duplicate systems built for control, needless complexity and requirements that drip out over time. Remedies: Design Thinking, documenting and timestamping requirements yourself, and an independent review for conflicts of interest. *(Requirement)*
- **Architecture and design.** "The fertile ground of the most unethical" practices: resume-driven nuggets, showing off, Conway's Law comfort zones, vested interests, fads (BPM, rules engines, Hadoop, NoSQL, ML, AI, blockchain without real need) and oversold non-functional requirements. Remedies: widen your network, organization-level review of alternatives, an independent body, Conway's Law as a checkpoint. *(Architecture and design)*
- **Coding and documentation.** Readable code is the best living documentation; use standards, peer review and scanning. Missing documentation often hides the job-security myth; put minimum documentation in the Definition of Done. *(Coding; Documentation)*
- 🆕 **Beyond the book: AI ethics for managers.** Accountability for AI-generated code; **don't** use AI to rate or write performance reviews; keep team data out of prompts; question AI features added as a fad.

## What this companion helps you do
- Name a gray area in the book's terms and test it (the four ethical-decision questions plus the glass-wall test).
- Separate genuine needs from personal agendas, with neutral questions instead of accusations.
- Find an **individual remedy** for this week and a **structural remedy** that prevents a repeat.
- Set team norms for AI tools, and push back on unsafe AI use in people processes.
- Know when something isn't a gray area at all and needs HR, legal, compliance or an ethics channel.

## Start it
**In Claude Code**
- Subagent: *"Use the ethics-sounding-board subagent. A peer wants a graph database and an AI layer for our SSO project. Something feels off."*
- Slash command: `/ethics-check only one developer understands billing, and she won't document it`
- Skills used: `ethics-review` and `ai-use-review` (in `.claude/skills/`).

**In other assistants**: paste [the role card](../../role-cards/ethics-sounding-board.md) as custom instructions.

Agent definition: [ethics-sounding-board](../../.claude/agents/ethics-sounding-board.md)

## Example session
> **You:** `/ethics-check` Use Team Atlas. Tomás's PRs are 900 lines of AI-generated code with no tests. Priya called it unreviewable. Is this an ethics issue or a skills issue?
>
> **Sounding board:** Both, and mostly a *system* issue. In Chapter 15's terms this sits under **Coding**: code that's more complex than necessary and hard to read raises the maintenance cost for everyone. 🆕 Beyond the book: with AI tools, the person who merges owns the code; Tomás should be able to explain every line.
> The four questions don't flag bad intent: nobody wrote down the expectations for PR size, tests or AI disclosure, so this is a gray area, not misconduct.
> - **Individual remedy (this week):** coach Tomás on small PRs and writing tests alongside the change (see `/role-play coach-tomas`).
> - **Structural remedy:** a team AI-use agreement (PR size limit, tests in the DoD, disclosure, same review standard, critiquing code and not coders) and code scanning. That also addresses how the feedback was given publicly.
> Want me to draft the agreement from `ai-use-team-agreement.md` for the team to discuss?

## Templates
| Template | Use it for |
|---|---|
| [ethics-decision-worksheet.md](templates/ethics-decision-worksheet.md) | Escalation screen, location in the SDLC, need vs motive, the four questions plus the glass wall, remedies |
| [ai-use-team-agreement.md](templates/ai-use-team-agreement.md) | 🆕 Team norms for AI tools, code accountability, data in prompts, people processes |
| [independent-review-checklist.md](templates/independent-review-checklist.md) | The structural remedy for requirements and architecture, with a Conway's Law checkpoint |

## Practice
Scenarios use the fictional [Team Atlas](../../context/examples/team-atlas.md), each with a 1–4 debrief rubric.
| Scenario | Skills practiced |
|---|---|
| [The billing module and the myth of job security](practice/billing-module-job-security.md) | Job security myth, documentation remedies |
| [Resume-driven architecture for SSO](practice/resume-driven-architecture.md) | Fads, Conway's Law, independent review |
| ["Just use AI to write the reviews"](practice/ai-performance-reviews.md) | 🆕 AI ethics: reviews, data in prompts, code accountability |

## Related companions
- [people-skills-sparring-partner](../03-people-skills/README.md) (Chapter 3): ethical decision making, and rehearsing the hard conversation.
- [metrics-goals-advisor](../14-art-of-management/README.md) (Chapter 14): collective knowledge, bus factor, sharing information wisely.
- [`design-review-facilitator`](../06-design-review/) (Chapter 6): an objective architecture review.
- [`requirements-estimation-advisor`](../08-requirements-estimation/) (Chapter 8): requirements practices.
- [`security-governance-advisor`](../12-software-security/) (Chapter 12): never compromising on security.
- [chief-of-staff](../../.claude/agents/chief-of-staff.md): if it spans several areas.

## Manager's Aid
No spreadsheet in the [Manager's Aid repo](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) maps directly to this chapter. Use the templates above instead.
