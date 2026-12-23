# Prompts: Chapter 6, Software Design Review

Use with the `design-review-facilitator` subagent in Claude Code, or the [role card](../../role-cards/design-review-facilitator.md) in any assistant. Replace `<...>`. Redact secrets, hostnames and customer data before pasting designs.

## 1. Is this requirement ready to design? (GIGO check)
**When to use:** a story arrives and someone's about to start designing.
```
Here's the requirement: <paste story and acceptance criteria>. Before any design, check it for gaps: user and outcome, acceptance criteria, non-functional expectations, dependencies, constraints. List the questions I should take to the PO.
```

## 2. Run the ASR test
**When to use:** "Do we really need a design review for this?"
```
Walk me through the ASR test for <requirement>. For each criterion (large new functionality, architecture impact, new tool/library, non-functional impact, public API, data model, heavily depended-on code, customer-facing UI/UX), ask me, record yes/no/unsure with a reason, and conclude.
```

## 3. Shape a minimal, intent-first HLD
**When to use:** it's an ASR and the designer is about to write 20 pages, or nothing at all.
```
Help <designer role> shape a 1–2 page HLD for <feature> using the HLD template: intent in 3–5 sentences, a box sketch, key decisions with alternatives, quality attributes affected, risks and open questions. Push back on anything that doesn't help a reviewer understand the intent.
```

## 4. Choose the review level
**When to use:** you need to right-size the review.
```
Given <feature, risks, teams affected, reversibility>, should this be an async review, a 45-minute meeting, or a formal review with an Architectural Review Group? Explain the trade-off and propose who reviews (roles).
```

## 5. Set up a standing review schedule
**When to use:** reviews happen randomly, or never.
```
Our sprints are <length>, releases <cadence>. Propose a documented design review schedule synced with that cadence: standing slot, async response time, how HLDs reach grooming before the sprint, and when an Architectural Review Group meets if we have several teams.
```

## 6. Prepare reviewers
**When to use:** a day before the review.
```
Write a short note to reviewers for the <feature> design review: what to read, the checklist to use, a request for their top 3 concerns in advance, and the ground rules (critique the design, not the designer).
```

## 7. AI first-pass review of a design
**When to use:** you want a second pair of eyes before the human review.
```
Here's a redacted design: <paste>. Check it against the four detailed-design areas (requirements summary with alternatives, functional design, non-functional design, topology) and the review checklist. List gaps by severity (blocker/condition/suggestion) and questions for the human reviewers. Don't approve or reject.
```

## 8. Facilitate a tense review
**When to use:** a senior and a junior engineer, or two seniors, clash over designs.
```
In our review, <role A> and <role B> tend to clash (<describe briefly>). Help me plan the agenda, ground rules and phrases to keep critique on the design, include remote attendees, and still reach a decision.
```

## 9. Write the decision and conditions
**When to use:** right after the review.
```
From these review notes: <paste>, write the decision log entry: decision (approved / with conditions / revisit), conditions with owners and dates, technical debt accepted with a repayment plan, and the deviation rule.
```

## 10. Decide whether a trade-off is acceptable technical debt
**When to use:** the deadline forces a compromise.
```
We want to ship <feature> without fully meeting <quality attribute> because <reason>. Help me decide whether this is acceptable, documented technical debt or a functional bug in disguise, and write the debt entry with impact and a repayment plan.
```

## 11. Handle a deviation during implementation
**When to use:** someone changed the approved design mid-sprint.
```
During implementation, <role> changed <what> from the approved design. Help me decide quickly whether it needs re-review, how to respond without shaming anyone, and how to make the deviation rule explicit for the team.
```

## 12. Respond to "let's just start coding"
**When to use:** a capable engineer wants to skip review.
```
<Senior role> wants to skip the design review for <feature> because <reason>. Help me prepare a short, respectful conversation that uses the ASR test, acknowledges their expertise and the time pressure, and proposes a right-sized review that fits this sprint.
```

## 13. Set up an Architectural Review Group
**When to use:** several teams change the same system.
```
We have <n> teams working on <system>. Following the book's advice on architecture in Scrum, help me set up an Architectural Review Group: members (roles), cadence, what reaches it (ASRs with cross-team impact), inputs, outputs and how it avoids becoming a bottleneck.
```
