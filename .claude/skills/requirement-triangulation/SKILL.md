---
name: requirement-triangulation
description: Test a questionable business requirement against the Project Business Objective, the MVP and the Total Cost of Ownership (Chapter 8, "Triangulation in software requirements"), uncover the true business need, and prepare a respectful conversation with the business owner.
---

# Requirement triangulation

Use this when a requirement feels too big, oddly specific, or disconnected from the project goal, and you need to challenge it without sounding like you're questioning the business's expertise. The book calls this "arguably the most dangerous zone" for a manager, and gives you a method: triangulate it like GPS does with three satellites.

## Steps
1. **Capture the requirement as written.** Give it a permanent ID (Chapter 13 insists every requirement has one) and record who asked for it and when.
2. **Restate the true business need.** Ask "what problem does this solve, and for whom?" Write the problem statement separately from the requested solution. If you can't write it, that's your first finding.
3. **Satellite 1: Project Business Objective.** Quote the project objective. Does the requirement support it, sit beside it, or contradict it? If it doesn't align, note the book's warning: there may be "other motivations hidden behind the requirement" to unearth, kindly.
4. **Satellite 2: Minimum Viable Product.** Would the first release still deliver validated learning without it? Could a thinner slice satisfy the need now, with the rest later?
5. **Satellite 3: Total Cost of Ownership.** List the lifetime costs, not just the build: testing on every future release, support, documentation, infrastructure, and the "lock-in" cost if it stops you adopting better technology later. Remember: no feature is cost-free, even one that needs no code.
6. **Read the triangle.** Three greens: accept. Mixed: propose a simpler solution to the true need or defer it past the MVP. Any red on the objective: escalate the question, not the person.
7. **Look for the simplest solution to the true need.** It often exists and is cheaper than the requested one.
8. **Prepare the conversation.** Lead with the shared objective, ask about the need, show the TCO, and offer two or three options. Never frame it as "you're wrong".
9. **Record the decision** (accepted, reshaped, deferred, declined) with its rationale, so it's traceable later.

## Questions to ask the business owner
- "Help me understand the situation where you'd use this. What happens today?"
- "If we shipped without it in the first release, what would break for you?"
- "Who else needs this? How often?"
- "What would 'good enough' look like for the first version?"
- "Here's what this costs us every release after it ships. Is it still worth it at that price?"

## Output format
Fill `companions/08-requirements-estimation/templates/requirement-triangulation-card.md` and save it as `context/drafts/YYYY-MM-DD-triangulation-<req-id>.md`:
```
Requirement: <ID> <as written>
True business need: <problem statement>
Objective fit: green / amber / red, because …
MVP test: in / thinner slice / later, because …
TCO: build … | per-release testing … | support … | lock-in risk …
Options: A … B … C …
Recommendation and conversation opener: …
Decision and date: …
```

## Quality check
- [ ] The true business need is written separately from the requested solution.
- [ ] All three satellites are assessed with a reason, not just a color.
- [ ] TCO includes recurring costs after launch, not only build cost.
- [ ] At least one simpler alternative is offered.
- [ ] The conversation opener starts from the shared objective and doesn't blame anyone.
- [ ] The decision is recorded with an ID so it can be traced.
