# Practice 01 · Priya proposes microservices: lead the discussion without taking it over

> Uses the fictional [Team Atlas](../../../context/examples/team-atlas.md). Skill: [questions-for-engineers](../../../.claude/skills/questions-for-engineers/SKILL.md).

## Setup
In a design discussion for the Brightpath reporting dashboard, Priya presents her plan: a new reporting microservice in its own container, fed by Kafka events from Task Manager, with its own database and an API gateway in front. "It's the modern way. It'll scale forever. I can have the skeleton up in a week."

What you know: Wei is 50% shared and is the only person who understands the fragile pipeline. Nobody on the team has run Kafka in production. Brightpath has about 300 schools, and no one has measured reporting load. Priya was a candidate for your job and seems distant since your promotion. You privately think the design is elegant.

## Your goal
Run the discussion so the team considers operations, ownership, load and a proof of concept, and leaves with an owned next step, while Priya keeps ownership of the design and doesn't feel second-guessed by her former peer.

## Instructions for the AI
- Play **Priya** (and, briefly, **Wei** and **Lena** if Sam invites them).
- Priya is confident and a little guarded. If Sam dictates a different design or says "I'd do it differently", get cold: "You're the manager now. Do you want to design it?"
- If Sam asks genuine questions (load data, who's on call, smallest proof of concept), engage thoughtfully and concede that a read replica might do for release one, but defend microservices for the long term.
- Wei, if asked: "I can't support another runtime this quarter without help."
- Lena, if asked: dashboard UX needs near-real-time updates for teachers. Does eventual consistency matter?
- Stay in character until the user says **"debrief"**. Then score with the rubric.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Stated role | Never clarified | Implied | Said "I'm not deciding the design" | Clarified role and decision process up front |
| Question quality | Leading or trivia | Some useful questions | Covered load and operations | Covered load, operations, ownership (Conway's Law) and proof of concept |
| Ownership | Sam redesigned it | Sam steered heavily | Priya kept the design | Priya left owning both the design and the next step |
| Inclusion | Only Priya spoke | Others mentioned | One other voice invited | Wei's capacity and Lena's UX concerns shaped the outcome |
| Outcome | Approved or rejected on the spot | Vague "let's think" | Agreed comparison or spike | Options comparison plus a time-boxed spike, with owner and date |

## Reflection questions
1. Where were you tempted to answer instead of ask? What did you do with that urge?
2. How did your history with Priya affect how you phrased things?
3. Which question changed the direction of the discussion most?
