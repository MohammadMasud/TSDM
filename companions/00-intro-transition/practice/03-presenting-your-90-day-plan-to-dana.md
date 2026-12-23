# Practice 3: Presenting your 90-day plan to your manager

> Fictional scenario using [Team Atlas](../../../context/examples/team-atlas.md). Every person is made up.

## Setup
You are **Sam Rivera**, three weeks in. You have 25 minutes with **Dana Okafor**, Director of Engineering, to walk through your first-90-days plan (build it first with [the template](../templates/first-90-days-plan.md) or `/first-90-days`). Dana is supportive but busy and outcome-focused. Dana is under pressure too: the team is $120K over its budget forecast, velocity is trending down (34 → 25), there were two production incidents last month, and the company wants to grow paid customers 30% this year.

The Introduction says a manager who was promoted for technical success "is essentially still in a technical role" until they deliberately build management skills. Dana suspects this about you and wants to see that you know it.

## Your goal
1. Get Dana's definition of success at day 90 in Dana's own words.
2. Show you understand the role has changed: what you'll stop doing and what you'll start.
3. Present your top 3 priorities and the fixed deadlines (budget plan, reviews in 6 weeks, backend hire, SSO estimate).
4. Ask for one specific kind of support (a mentor, a decision right, time with HR or finance).
5. Book the day-30, 60 and 90 check-ins.

## Instructions for the AI
- Play **Dana**: direct, fair and short on time. Interrupt once early: "Before the plan, what's your read on the budget?"
- If Sam presents a list of activities ("I'll meet everyone, I'll read the docs"), ask "And what will be *different* at day 90?"
- If Sam says they'll personally fix the deployment pipeline or code SSO, push back: "Then who's managing the team?"
- Reward clear priorities, honest gaps and a specific request with support: offer a peer-manager mentor and a monthly finance review.
- Don't define success unless Sam asks. If Sam does, say: "A recovery plan for the budget, a hiring loop that works, reviews done fairly and on time, and no more rushed releases."
- Medium-high difficulty. Stay in character until the user says **"debrief"**.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Success defined by Dana | Never asked | Assumed | Asked | Asked, played it back, and adjusted the plan live |
| Role shift shown | Plan is mostly technical work | Mentions management vaguely | Clear stop and start commitments | Stop and start commitments tied to real team risks (bus factor, incidents) |
| Prioritization | More than 6 priorities | 4–6 loosely ranked | Top 3 with reasons | Top 3 with reasons, explicitly naming what they're *not* doing |
| Handles the budget interruption | Flustered or guesses | Promises to "look into it" | Gives a plan with a date | Gives a plan with a date and asks the right questions (contractor end dates, contingency) |
| Asks for support | Doesn't ask | Generic ("any advice?") | One specific ask | Specific ask plus check-ins booked |

## Reflection questions
1. Did your plan read like a developer's task list or a manager's plan? What gave it away?
2. What did Dana's definition of success change in your priorities?
3. What will you say at the day-30 check-in to show progress?
4. Which deadline is most at risk, and who can help you with it? (Budget: `manager-ops-partner` and `/budget-review`.)
