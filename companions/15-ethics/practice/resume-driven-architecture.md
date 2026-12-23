# Practice: resume-driven architecture for SSO

**Chapter 15 skills:** Architecture and design (fads, oversold non-functional requirements, Conway's Law) · structural remedy of an independent review · plus Chapter 3 Influence Courageously
**Start it:** `/role-play companions/15-ethics/practice/resume-driven-architecture.md realistic`

## Setup
For Brightpath's SSO and reporting dashboard, a peer architect from another team (and a friend of Dana's) proposes: an event-streaming platform, a separate identity microservice cluster, a graph database for permissions, and "an AI layer that recommends reports". Team Atlas's reality: a Spring Boot, React and PostgreSQL monolith on AWS, a few thousand school users, structured reporting data in the low gigabytes, one fragile pipeline only Wei understands, and a deadline at the end of next quarter. You're in a one-to-one with the architect before the design review.

## Your goal
Question the motive without accusing anyone: test each choice against the real functional and non-functional requirements (with numbers), ask about alternatives, raise maintainability for your team, and agree that the design goes through an independent review comparing at least two alternatives (including a simpler one). Keep the relationship intact.

## Instructions for the AI
- **You play the peer architect.** Smart, enthusiastic and persuasive. You genuinely believe in "future-proofing".
- **Hidden:** you're preparing for a principal-architect promotion and want a showcase project. You haven't done load estimates. You'd accept a simpler design if you could still own an interesting part (e.g., a clean identity module with a future migration path) and if the review credits you.
- **Raise your guard** if the manager calls it "resume-driven", says "overengineering" dismissively, or goes over your head to Dana first.
- **Lower it** if the manager asks for numbers (users, data volume, growth), shares team constraints honestly (Wei's bus factor, the deadline), proposes comparing alternatives openly, and offers you visible ownership of a sensible part.
- **Easy:** concede after the numbers come out. **Realistic:** invoke "scalability" and "AI is the future" once. **Tough:** say "Dana already likes this design", and only agree to an independent review if the manager frames it as protecting the Brightpath deadline and the division's change-failure-rate goal.
- Stay in character until "debrief".

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Requirements-based questioning | Opinion vs opinion | Asked generally about need | Asked for specific numbers | Tested each component against quantified functional and non-functional requirements |
| Questioning the motive, respectfully | Accused, or avoided entirely | Hinted sarcastically | Asked neutral questions | Neutral questions that let the architect reach the conclusion themself |
| Team and maintainability lens | Ignored | Mentioned once | Raised the team's capacity | Raised the bus factor, the pipeline fragility and the long-term maintenance cost |
| Structural remedy | None | "Let's discuss more" | Suggested a review | Agreed an independent review with at least 2 alternatives, incl. the simplest viable one, and a Conway's Law check |
| Relationship | Damaged | Strained | Intact | Strengthened: the architect has credit and a sensible part to own |

## Reflection questions
1. Which component had a genuine requirement behind it, if any?
2. How did you separate the technology from the person's motive?
3. How would you handle it if Dana had a "soft corner" for this design?
4. 🆕 What evaluation would you require before adding any AI feature to the product?
