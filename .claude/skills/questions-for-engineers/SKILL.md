---
name: questions-for-engineers
description: Prepare the questions a manager should ask in architecture, system design, scalability, code-quality and refactoring discussions (Chapter 10), so they lead and improve the team's thinking without micromanaging or taking over the design.
---

# Questions for engineers

A former developer's biggest temptation as a new manager is to solve the problem themselves. Good questions do more: they surface assumptions, spread ownership, and teach. Use this before a design discussion, an architecture proposal, a scalability debate, a code-quality conflict or a refactoring request.

## Steps
1. **Name the discussion type**: architecture proposal, system design, scalability, code quality or clean code, refactoring or technical debt.
2. **Clarify your role in the meeting.** Are you the decider, an approver, or a sponsor ensuring a good process? Say it at the start, so engineers know whether you're deciding.
3. **Pick five to eight questions** from the bank below. Choose for the riskiest unknowns, not to show what you know.
4. **Plan your listening.** Who usually stays quiet? Invite them by name. Who usually anchors? Ask them to go last on one question.
5. **Agree outcomes**: a decision, a spike or proof of concept, or a follow-up review. Record who owns what.
6. **Check yourself afterwards**: did you ask more than you told? Did the team leave owning the design?

## Question bank
**Architecture proposals (styles, SOA, microservices, layering)**
- "What problem does this solve that we can't solve with what we have?"
- "What does this make easier, and what does it make harder?"
- "How will we run it: deploy, monitor, debug at 2 a.m.? Who's on call?"
- "Which team owns each part? Does that match how we're organized?" (Conway's Law)
- "What's the smallest proof of concept that would tell us we're wrong?"
- "What would make us regret this in two years?"

**System design**
- "What are the non-functional requirements: load, response time, availability, data growth, security?"
- "Is it feasible technically *and* financially?"
- "Where are the single points of failure?"
- "What did we assume about usage, and how will we know if it changes?"

**Scalability**
- "Is the bottleneck processing or data? How do we know?" (Measure before you scale.)
- "Would load balancing, caching or asynchronous processing be enough before anything bigger?"
- "If we cache, how stale can the data be before users are hurt?"
- "Are we considering sharding? Can we use the database's own support instead of building it?"
- "Where would eventual consistency surprise a user?"

**Code quality and clean code**
- "What does 'clean' mean for us? Do we have written standards (naming, small classes, DRY, error handling, unit tests)?"
- "Is this code easy for the next person to read? Who's the next person?"
- "Would we be comfortable changing this next month without fear?"
- "How do we review AI-generated code? Can the author explain every part?"

**Refactoring and technical debt**
- "Where are we scared to touch the code?" (The book's air-raid siren.)
- "Do we have the tests to refactor safely? If not, what's the first step?"
- "What's on our 'Technical Debt to Pay' note, and what does each item cost us per release?"
- "Is this code-level refactoring, or has the purpose changed enough to need architectural refactoring?"
- "Is the system near end of life, so we shouldn't invest?"

## Phrases that keep you out of micromanaging
- "I'm not going to decide the design. I want to make sure we've considered…"
- "Walk me through how you'd know this works."
- "What would you need from me to make this succeed?"
- "Disagree with me if I'm wrong. I'm a few years out of the code."

## Output format
Save to `context/drafts/YYYY-MM-DD-questions-<topic>.md`: discussion type, your stated role, the five to eight chosen questions in order, who to invite to speak, the outcome you'll aim for, and a short post-meeting self-check.

## Quality check
- [ ] Questions target the riskiest unknowns, not trivia.
- [ ] At least one question each on operations, ownership (Conway's Law) and proof (spike or prototype).
- [ ] No question presupposes the answer you'd prefer.
- [ ] You stated your role (decider, approver or sponsor).
- [ ] Quieter voices have a planned way in.
- [ ] The meeting ends with an owned outcome.
