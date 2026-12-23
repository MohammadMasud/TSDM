# Practice 1: Northwind debates SAFe

**Companion:** `methodology-advisor` · **Skill:** `methodology-fit` · **Time:** 30 minutes

## Setup
You are Sam Rivera, manager of Team Atlas at Northwind Learning (see `context/examples/team-atlas.md`). Northwind has 120 engineers, runs Scrum in 2-week sprints, and "the company is debating a move to SAFe". Dana Okafor, your director, has asked each manager for a position before the engineering leadership meeting next week.

What you know:
- About a dozen Scrum teams share one product platform. Cross-team dependencies cause surprises at release time.
- Your own team's velocity has fallen (34, 31, 36, 22, 28, 25), and two incidents last month came from rushed releases.
- Wei, your DevOps engineer, is shared 50% with another team; the pipeline is fragile and only Wei understands it.
- Jordan (PO) adds "urgent" items mid-sprint.
- A VP who championed SAFe at a previous company is pushing for a full rollout with Agile Release Trains, PI Planning and new roles.

## Your goal
Form and defend a position using the book's view of SAFe: it promotes alignment across many teams but is complex and somewhat rigid, and "at least use the principles behind the SAFe model" if not the whole framework. Your position should:
- name the problem SAFe would be solving (and the problems it wouldn't, like your team's own Scrum health),
- compare at least three options (full SAFe, SAFe principles with a light coordination layer, improve current Scrum plus CI/CD),
- state the preconditions (CI/CD, business buy-in, training, executive sponsorship),
- propose a time-boxed experiment and how to measure it.

## Instructions for the AI
- Part 1: act as the **Methodology Advisor** and run the `methodology-fit` skill with Sam (ask the context questions; help draft a decision record).
- Part 2: when Sam says "meeting", play **the SAFe-championing VP** in the leadership meeting. Stay in character until the user says **"debrief"**.
- As the VP, be confident and persuasive: "SAFe fixed exactly this at my last company", "Half-measures never work", "PI Planning will solve the dependency mess." Push hard but fairly. Concede a point when Sam backs it with evidence from Northwind's situation.
- If Sam argues against SAFe purely from opinion, press: "So what's your alternative for cross-team dependencies?"
- If Sam proposes an experiment with clear measures, show genuine interest.

## Debrief rubric
| Criterion | 1 (beginning) | 2 (developing) | 3 (solid) | 4 (excellent) |
|---|---|---|---|---|
| Problem framing | Pro or anti SAFe as a belief | Names a problem vaguely | Separates cross-team dependency problems from team-level Scrum health | Quantifies the problem with Northwind data |
| Options and trade-offs | One option | Two options, thin trade-offs | Three options with costs and benefits | Options linked to specific SAFe principles (e.g., cadence, limit WIP, organize around value) |
| Preconditions | Ignored | Mentioned | CI/CD, training, sponsorship assessed | Shows what fails if each is missing (e.g., fragile pipeline + release trains) |
| Experiment design | None | "Let's try it" | Time-boxed with measures | Measures, review date and a clear exit criterion |
| Influence with a senior leader | Combative or silent | Defensive | Respectful, evidence-based | Finds common ground and leaves the VP with a decision they can support |
| Use of the book | None | Generic agile talk | Uses the book's view of SAFe | Also uses agile myths and truths (not a silver bullet; culture change) appropriately |

## Reflection questions
1. Which part of your position depends on facts you don't have yet? How will you get them?
2. If leadership chooses full SAFe anyway, how will you make it work for your team?
3. What would you tell Team Atlas about the debate, and when?
