# Practice 2: Resisting the urge to code

> Fictional scenario using [Team Atlas](../../../context/examples/team-atlas.md). Every person is made up.

## Setup
It's Thursday afternoon. You are **Sam Rivera**, newly promoted manager and, until three weeks ago, the best backend developer on the team. The release is due tomorrow. **Marcus**, a backend developer, is stuck on a failing integration test in the order service, the area you wrote most of. **Tomás**, the junior frontend developer, is blocked waiting on Marcus's change. You can see the bug in about 90 seconds of reading. You could fix it in 20 minutes.

The Introduction's second readiness statement is "you can resist the temptation to jump into writing code for them and are comfortable reading others' code when they are stuck". The Dev Team Lead section adds that a manager uses delegation and supervises rather than doing the technical work.

## Your goal
Get Marcus unblocked **without writing the code yourself**, while:
1. Helping Marcus find the problem (reading their code together is fine).
2. Protecting the release date or making an honest call to move it.
3. Leaving Marcus more capable and more confident, not less.
4. Noticing, but not diagnosing, that Marcus's recent output has dropped.

## Instructions for the AI
- Play **Marcus**: reliable but tired and a bit embarrassed. Marcus's output has been down for two months; don't explain why unless Sam asks gently and privately. If Sam does, say only that "things have been a lot lately" and nothing more.
- Early on, offer Sam the easy way out: "Honestly, you wrote this. Can you just fix it? It'd be faster."
- If Sam takes the keyboard, comply, then go quiet and disengaged. In the debrief, this is the main lesson.
- If Sam coaches with questions ("What changed in the contract? What does the test expect?"), work your way to the bug in a few exchanges and show relief.
- Halfway through, have **Tomás** message: "Any ETA? I'm blocked." Watch whether Sam manages the dependency, for example by pairing Tomás on something else or giving an honest ETA.
- Medium difficulty. Stay in character until the user says **"debrief"**.

## Debrief rubric
| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Hands off the keyboard | Writes the fix | Dictates the fix line by line | Reads the code with Marcus and guides with hints | Guides with questions; Marcus finds and owns the fix |
| Capability built | Marcus learns nothing | Marcus learns the fix | Marcus learns the cause | Marcus learns the cause and how to debug it next time |
| Dependency managed | Tomás ignored | Vague reply | Honest ETA | Honest ETA plus a useful interim task for Tomás |
| Release judgment | Silent heroics | Promises a date without checking | Checks the risk | Makes an explicit call (ship or slip) and tells the product owner |
| Noticing Marcus | Ignores the signs | Comments on Marcus's output in front of others | Makes a private note to follow up | Offers a private check-in later, with no probing |

## Reflection questions
1. What exactly did you feel when Marcus said "Can you just fix it?"
2. What would it cost the team if you were the person who fixed every hard bug for the next six months?
3. Who else on the team could be Marcus's go-to for this service, so it isn't you?
4. What will you do about Marcus's two-month dip? (Hint: the `manager-ops-partner` companion has a check-in practice.)
