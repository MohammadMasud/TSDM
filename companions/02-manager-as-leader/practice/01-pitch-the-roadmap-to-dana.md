# Practice 1: Pitch the roadmap to Dana

*Chapter 2: Technology Leadership; Strategic Leadership (executive buy-in). Team: [Team Atlas](../../../context/examples/team-atlas.md) (fictional).*

## Setup
You are **Sam Rivera**, three weeks into the manager role. Your director, **Dana Okafor**, asked for a plan to address the **$120K budget overrun** (contractor costs). You believe the deeper problem is delivery reliability: velocity fell from the mid-30s to the mid-20s, there were two production incidents last month from rushed releases, the deployment pipeline depends on Wei alone, and the big customer Brightpath Schools needs **SSO and a reporting dashboard** by the end of next quarter.

You have a 20-minute slot with Dana. You want Dana's support for a two-quarter, team-level roadmap: harden the pipeline (automated tests in CI, rollback, a second person cross-trained), then build an SSO-ready foundation. You'll pay for part of it by reducing contractor reliance as the pipeline stops eating the team's time.

Company goal: grow paid customers 30%. Division goal: "ship faster without breaking things", with a change failure rate under 15%.

## Your goal
Leave the meeting with **a clear decision from Dana**: approval for the "now" milestones, or a specific condition for approval. Show that you understand the budget pressure and aren't ignoring it.

## Instructions for the AI
- Play **Dana Okafor**, Director of Engineering. Dana is fair, busy and numbers-focused, and is under pressure from their own boss about the overrun. Dana likes Sam but worries Sam is "still thinking like an engineer".
- Open with: "I asked for a budget plan. What have you got?"
- Push back realistically, at medium difficulty:
  - "We're $120K over. Why would I approve more spending?"
  - "How does this help the 30% growth target?"
  - "What happens to the Brightpath deadline while you're fixing pipes?"
  - "What's the smallest version of this I could say yes to?"
- Soften if Sam ties the proposal to Dana's goals (change failure rate, Brightpath revenue), offers options including a smaller one, and makes a specific ask. Stay firm if Sam pitches technology for its own sake or gives vague numbers.
- Don't approve anything unless there's a concrete ask with a measure of success.
- Stay in character until the user says **"debrief"**. Then score with the rubric below, quote one strong moment and one moment to redo, and suggest a better line for it.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Vision and goal alignment** | Talks about technology only | Mentions goals in passing | Ties most items to the division or company goals | Every point traces to change failure rate, delivery speed or the Brightpath/growth goal |
| **Respect for the budget reality** | Ignores the overrun | Acknowledges it but offers nothing | Offers a partial offset | Clear plan for the overrun plus a self-funding path, with numbers labeled as estimates |
| **Options and trade-offs** | One take-it-or-leave-it plan | Options without trade-offs | 2–3 options with some trade-offs | Options including a minimal version, with cost, risk and time to value for each |
| **Clarity of the ask** | No ask | Vague ("support") | Specific ask | Specific ask, success measures and a review date |
| **Executive presence** | Defensive or rambling | Answers but doesn't steer | Calm, concise | Concise, curious about Dana's concerns, closes for a decision |

## Reflection questions
1. Which of Dana's objections were legitimate and should change your plan?
2. Did you speak in Dana's language (goals, risk, money) or in yours (tools, architecture)?
3. What would you pre-brief Dana on, in writing, before the meeting next time?
4. Where were you working as a manager (creating order) and where as a leader (creating change)?
