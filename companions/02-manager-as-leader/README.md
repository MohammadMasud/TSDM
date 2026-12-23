# Chapter 2 companion: Manager as a Leader → `leadership-advisor`

> Management creates order through processes; leadership creates change through a vision. This companion helps you practice the second half.

## The chapter in brief
- **Opening: management vs. leadership.** The chapter uses John Kotter's distinction: management creates order through processes, and leadership creates change through a vision. You can manage without leading, but in software development it's hard, and leadership is what lets you contribute to the company's future, not just its day-to-day.
- **Technology Leadership: you're on the roadmap.** Senior leaders usually create the company roadmap, but managers implement it on the ground, so understanding road-mapping helps your career. The technology roadmap is a big part of the company roadmap, driven by the company vision and technology trends.
- **Technology Leadership: 1–3 years.** A technology roadmap usually spans 1–3 years, with short-term and medium-term milestones.
- **Technology Leadership: review the stacks.** Invest more in the product and technology stacks that align with the vision and trends. Where there are gaps, propose a transformational program.
- **Technology Leadership: process and people.** Process improvement is often overshadowed by technology, so don't let it be. Align people and skills with where the company is heading (for example, AI-based solutions), and plan to retrain or adjust the workforce.
- **Strategic Leadership: initiate and include.** Join the group building the roadmap, or initiate it, and run an ideation program for input. Get executive buy-in, because these initiatives need significant resources.
- **Strategic Leadership: stakeholders and change.** Understand the supporters and those who resist, whether for legitimate reasons or from ego. Iterate (draft → trusted group → refine → finalize), then present the roadmap and run a "marketing" campaign as a change leader.
- **Honest timing.** The author notes that strategic leadership isn't expected in your first few years as a manager. Start with a team-level roadmap that supports the company's.

## What this companion helps you do
- Turn "we should really fix X" into a **tech vision and strategy memo** that leadership can say yes to.
- Build a **1–3 year technology roadmap** across three lenses: Product & Tech stack, Process, People & Skills.
- **Map stakeholders**, secure an executive sponsor, and plan the buy-in campaign.
- Run an **ideation session** that widens ownership of the roadmap.
- **Rehearse** pitching to your director, winning over a skeptic, and talking with your team about future skills.

> 🆕 Beyond the book: The companion can red-team your memo by playing a skeptical reader, and it prompts you to treat AI-assisted development as an explicit People & Skills item in your roadmap.

## Start it
**In Claude Code**
```
Use the leadership-advisor subagent. Use context/examples/team-atlas.md as my team.
I want to propose investing in pipeline reliability before the SSO work. Help me write a strategy memo for Dana.
```
Slash command:
```
/tech-strategy-memo pipeline reliability and an SSO-ready platform for the next 12 months
```
Skills it uses: `tech-roadmap-and-strategy-memo` and `roadmap-buy-in-campaign`.

**In ChatGPT, Gemini, Copilot or similar:** paste the [role card](../../role-cards/leadership-advisor.md) as custom instructions, then describe your situation.

## Example session (Team Atlas, fictional)
> **Sam:** Dana wants a plan for the budget overrun, and I also think our pipeline is the real reason we keep breaking things. Can I pitch an investment while we're over budget?
>
> **Leadership Advisor:** You can, if you tie it to the goal Dana is measured on: "ship faster without breaking things", with a change failure rate under 15%. Two incidents last month came from rushed releases, and the pipeline has a bus factor of 1 (Wei). Before we draft anything, one question about altitude: is this a team-level plan for the next two quarters, or input to Dana's annual roadmap?
>
> **Sam:** Team-level, for now.
>
> **Leadership Advisor:** Good, that's the right size for week 3. Let's look at three lenses. **Tech stack:** invest in pipeline automation and the SSO foundation that Brightpath Schools needs. **Process:** release readiness, so testing stops getting squeezed (Aisha's point). **People & skills:** cross-train a second person on the pipeline, and agree on review standards for AI-generated code after the Priya and Tomás clash. Here are three options: (A) harden the pipeline only, (B) harden the pipeline plus an SSO-ready foundation, (C) defer and absorb. I'd lean toward B because it serves both the reliability goal and the 30% growth goal through Brightpath. Should I draft the memo with B as the recommendation and A as the fallback, then red-team it as Dana?

## Templates
- [Tech vision and strategy memo](templates/tech-vision-and-strategy-memo.md)
- [Technology roadmap (now / next / later)](templates/technology-roadmap.md)
- [Stakeholder map](templates/stakeholder-map.md)
- [Ideation session plan](templates/ideation-session-plan.md)

## Practice
1. [Pitch the roadmap to Dana](practice/01-pitch-the-roadmap-to-dana.md): get a yes on a reliability and platform investment while over budget.
2. [Winning over a skeptical stakeholder](practice/02-winning-over-a-skeptical-stakeholder.md): Jordan thinks your roadmap slows down features.
3. [Skills realignment conversation](practice/03-skills-realignment-conversation.md): talk with the team about future skills, AI tooling and a retraining plan.

More prompts: [prompts.md](prompts.md). Practice team: [Team Atlas](../../context/examples/team-atlas.md).

## Related companions
- [Transition coach](../00-intro-transition/README.md) ([`transition-coach`](../00-intro-transition/)): if you're still in your first 90 days, start there.
- [Manager ops partner](../01-software-development-manager/README.md) ([`manager-ops-partner`](../01-software-development-manager/)): budget, forecast, capacity and career plans behind your roadmap.
- [`methodology-advisor`](../05-methodologies/): the Process lens raises "Scrum or SAFe?"
- [`tech-advisor-for-managers`](../10-tech-skills/): you need to understand an architecture option well enough to lead it.
- [`devops-maturity-advisor`](../11-devops-infrastructure/): the roadmap centers on CI/CD and the cloud.
- [`people-skills-sparring-partner`](../03-people-skills/): rehearse negotiation and influence with a specific stakeholder.
- [`metrics-goals-advisor`](../14-art-of-management/): turn milestones into measurable goals.

## Manager's Aid
No Manager's Aid spreadsheet maps directly to Chapter 2. Two are useful supports:
- [Capacity Planning and Project Allocations](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx): see who is allocated where before you plan the People & Skills lens.
- [Project Cost Estimation Template](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx): cost a transformational program before you ask for it.

Privacy reminder: see [PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md). Abstract confidential strategy before sharing it with any AI tool.
