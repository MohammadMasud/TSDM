# Prompts: Chapter 5, Software Development Methodologies

Use with the `methodology-advisor` subagent in Claude Code, or the [role card](../../role-cards/methodology-advisor.md) in any assistant. Replace `<...>`; use role labels, not names.

## 1. Choose an SDLC for a new project
**When to use:** a new project is starting and nobody has asked "how will we work?"
```
Help me choose an SDLC for <project>. Ask me context questions first (requirement stability, business involvement, contract, team skills and size, number of teams, CI/CD, architecture risk, culture). Then give 2–3 options with trade-offs and preconditions, and a recommendation.
```

## 2. Check whether we're ready for agile
**When to use:** leadership says "go agile", or Scrum isn't delivering what was promised.
```
Run the agile readiness check with me for <team/org>. For each precondition, ask for evidence, score 0–2, and tell me the top 3 actions. Be honest if the book's advice would be to use an iterative method instead.
```

## 3. Form a position on SAFe
**When to use:** your organization is debating SAFe.
```
My organization (<size, number of teams>) is considering SAFe. Problems we see: <...>. Help me compare full SAFe, SAFe principles with a light coordination layer, and improving what we have. Tie options to specific SAFe principles and list preconditions.
```

## 4. Explore the Spotify model
**When to use:** someone proposes squads, tribes, chapters and guilds.
```
Explain how squads, tribes, chapters and guilds would map onto our org: <describe teams>. What problems would it solve, what risks (too much autonomy, unclear functional management) would it create, and what would we need in place first?
```

## 5. Design a hybrid for a fixed-price or regulated project
**When to use:** the customer needs upfront scope, cost and dates, but you expect change.
```
We must deliver <project> under <fixed price / RFP / regulator sign-off>. Help me design a hybrid: a baseline plan for the contract, agile delivery inside it, a change process after baseline, and protected acceptance testing. Explain it in plain business language.
```

## 6. Debunk agile myths kindly
**When to use:** a stakeholder says "agile means no plan" or "agile means fast".
```
A <role> believes <myth>. Using the book's "Myth and Truth about Agile", help me prepare a short, warm conversation that corrects it, ties to their goals, and ends with one concrete ask.
```

## 7. Tailor Scrum for our reality
**When to use:** Scrum "by the book" keeps colliding with your context.
```
We run Scrum but <constraints: shared specialists, remote team, external approvals...>. Build a tailoring plan: adopt now, adapt, skip for now, learning plan, measures and a review date.
```

## 8. Decide whether to adopt XP practices
**When to use:** quality is slipping and you're considering pairing, TDD or more CI.
```
Our symptoms: <defects, fragile code, knowledge silos, review backlog>. Which XP practices (pair programming, TDD, continuous integration, refactoring) would help most, what do they cost, and how could we trial one for two sprints?
```

## 9. Make the case for pair programming on a hard problem
**When to use:** a complex refactor or a knowledge silo (bus factor of 1).
```
Help me make a short case to my director for pair programming on <component>, which only one person understands. Address the "redundant cost" objection with the benefits the book names: fewer bugs and less concentrated knowledge.
```

## 10. Bring design thinking into a requirement
**When to use:** a stakeholder arrives with a solution instead of a problem.
```
A stakeholder asked for <requested solution>. Help me plan a conversation that steers toward the real problem, using empathy, observation, personas and continuous feedback, and suggest 2–3 alternative solutions to explore.
```

## 11. Plan the team space
**When to use:** facilities offers "a big conference room" for the agile team, or you're setting hybrid office norms.
```
We're being offered <space/arrangement> for the team. Using the book's "Myths and truths of collocation", help me list what the team needs (workspace, quiet, breaks, remote inclusion) and draft a proposal to facilities and my director.
```

## 12. Write the methodology decision record
**When to use:** after a decision, so the reasons survive.
```
Write a methodology decision record for: <decision>. Context: <...>. Options considered: <...>. Include preconditions with status and owners, consequences, how we'll communicate it, and a review date.
```

## 13. Bring AI coding assistants into the methodology
**When to use:** the team's use of AI tools is changing where time goes.
```
Our team uses AI coding assistants heavily. Symptoms: <review backlog, test gaps, faster coding>. How should our methodology adapt (DoD, CI, pairing, TDD, review capacity)? Frame it as a two-sprint experiment with guardrails.
```
