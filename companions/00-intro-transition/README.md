# Introduction companion: Transition Coach

> Book: *Transitioning into a Software Development Manager* (Mohammad Masud, 2022), **Introduction**
> Agent: `transition-coach` · Role card: [role-cards/transition-coach.md](../../role-cards/transition-coach.md)

## The chapter in brief
- **What's unique about managing software developers?** Software is creative work, like painting or the performing arts. Developers are independent and resist rigid structure and orders. They take pride in their technical prowess and want their manager to be "as good as them", so earning their respect is the precondition for influencing them. The talent market is competitive, which leaves a small margin for error in hiring and retention.
- **When is the time to transition?** You can set the time on your own terms. The author separates the *time* factor from the *place* factor and gives three self-assessment statements: talking to technical people to solve their problems excites you; you can resist writing their code for them and are comfortable reading it; and you value an organic structure that creates a multiplier effect of people and technology.
- **Roadmap of the journey** (Figure 1): Developer → Development Team Lead → Development Manager. Ideally you go through each role; on small teams the roles can overlap, and some people with natural people skills skip the lead stage.
- **Developer**: master the subset of technical skills a manager needs, see them from a supervising perspective, then study the management skills you've mostly been on the receiving end of.
- **Development Team Lead**: the "pre-manager" stage. You inherit a team rather than hiring one, estimate, design, assign work, review designs and code, coordinate UAT and triage, and take part in deployments. Soft skills include delegation and first-line conflict resolution (watch for behavioral conflict "camouflaged" as technical conflict).
- **Development Manager**: if you were promoted as a reward for technical success, you're still essentially in a technical role. Accepting that you need new skills is the biggest step. Then prioritize a checklist of skills, practice them on the job, use the Manager's Aid templates, and assess your progress and course-correct.
- **Non-software-development roles** (such as an IT manager): go through the whole book, keeping your existing skills and seeing them through a software manager's lens. Figure 2 shows how the skills of developer, lead and manager overlap.

## What this companion helps you do
- Decide **whether and when** to move into management, with evidence rather than a gut feeling.
- Place yourself on the roadmap and get the **reading and practice path** for your position.
- Build a **prioritized skill-gap plan** with 3–5 skills you'll practice in your real job.
- Write your own **first-90-days plan** as a new manager.
- **Rehearse** the moments that make or break a transition: the former peer who wanted your job, the pull to fix the code yourself, and your first plan review with your manager.

## Start it
**Claude Code**
```
Use the transition-coach subagent. I'm a senior developer and my manager just offered me the team lead role. Am I ready?
```
```
/first-90-days I was promoted from within my team 3 weeks ago; use context/examples/team-atlas.md
```
Skills: `transition-readiness-check` and `first-90-days-plan`.

**ChatGPT, Gemini, Copilot or others**: paste [the role card](../../role-cards/transition-coach.md) as custom instructions, then describe your situation without names or sensitive details.

## Example session (Team Atlas)
> **You:** Use context/examples/team-atlas.md. I'm three weeks in. Honestly, I still feel like a developer with extra meetings.
>
> **Transition Coach:** That's an honest place to start, and the book would call it normal: if you were promoted for your technical success, you're "essentially still in a technical role" until you deliberately build management skills. Let's check the *time* factor. The second statement is "you can resist jumping in to write code for them". When did you last write production code on this team?
>
> **You:** Last Thursday. Marcus was stuck, so I fixed the failing integration test myself.
>
> **Transition Coach:** Thanks for being straight about it. I'd rate that a 1 for now, and that's useful information, not a verdict. What happened to Marcus afterwards?
>
> **You:** Marcus went quiet. And Marcus's output has been dropping for two months anyway.
>
> **Transition Coach:** So there are two threads: your habit of coding on the critical path, and a team member who may need a check-in. For your skill-gap plan, I'd propose (1) delegation, from the book's Ch 3, practiced by pairing Priya and Marcus on the next billing change while you review only the design, and (2) one-on-ones, starting this week. For Marcus's dip, the [`manager-ops-partner`](../01-software-development-manager/) has a practice scenario that treats it as a check-in first, not a performance plan. Want to rehearse the coding moment first? It's `practice/02-resisting-the-urge-to-code.md`.

## Templates
- [Transition readiness self-assessment](templates/transition-readiness-self-assessment.md): the book's uniqueness factors, the three "time" statements with evidence, the place factor, and a team-lead skills inventory.
- [Skill-gap plan](templates/skill-gap-plan.md): 3–5 active priorities, technical skills through a manager's lens, a progress log.
- [First 90 days plan](templates/first-90-days-plan.md): your own first quarter: listen and learn, stabilize, improve.

## Practice
1. [The first 1:1 with the peer who wanted your job](practice/01-first-one-on-one-with-priya.md): earning respect without pulling rank.
2. [Resisting the urge to code](practice/02-resisting-the-urge-to-code.md): unblock Marcus without touching the keyboard.
3. [Presenting your 90-day plan to Dana](practice/03-presenting-your-90-day-plan-to-dana.md): show your manager you know the role has changed.

Ready-made prompts: [prompts.md](prompts.md).

## Related companions
- [Ch 1 Software Development Manager: `manager-ops-partner`](../01-software-development-manager/README.md): hiring, budgets, building a team and performance management.
- [Ch 2 Manager as a Leader: `leadership-advisor`](../02-manager-as-leader/README.md): technology and strategic leadership.
- [`people-skills-sparring-partner`](../03-people-skills/) (Ch 3): rehearse hard conversations, delegation and feedback.
- [`tech-advisor-for-managers`](../10-tech-skills/) (Ch 10): technical skills through a manager's lens.
- [`metrics-goals-advisor`](../14-art-of-management/) (Ch 14): the Part V "art of management" habits.

## Manager's Aid
The Introduction recommends using the templates in the book's [Manager's Aid repository](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager) to save time. To start with:
- [Capacity Planning and Project Allocations.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx): see who is working on what in your first 30 days.
- [ManaagersAid-Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/ManaagersAid-Template.xlsx): the general Manager's Aid workbook.
- [Team Maturity Status.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Team%20Maturity%20Status.xlsx): a baseline of where your team stands.

Keep your real notes private: see [PRIVACY-AND-SAFETY.md](../../PRIVACY-AND-SAFETY.md).
