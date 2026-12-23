---
name: ethics-review
description: Work through an ethical gray area in software development (job-security hoarding, self-serving or dripped requirements, resume- or fad-driven architecture, vested-interest tool choices, unreadable code, missing documentation) with the Chapter 15 individual and structural remedies and the Chapter 3 ethical-decision questions. Use when something about a requirement, design or practice "feels off".
---

# Ethics review

## Steps
1. **Restate neutrally.** Describe the situation as a practice, not a person ("a requirement for a new workflow tool, when the organization already has one"), using role labels.
2. **Screen for escalation.** Possible fraud, safety risk, discrimination, harassment, data-protection breach, security incident or retaliation? If yes: say that it needs HR, legal, compliance, security or the ethics or whistleblowing channel; help prepare to raise it; stop the analysis there.
3. **Locate it in Chapter 15**:
   - *Myth of job security*: control or knowledge hoarding.
   - *Requirements*: a duplicate capability built for control; needless complexity; requirements dripped over time.
   - *Architecture and design*: resume-driven or show-off choices; Conway's Law comfort zone; solutions pushed by a vested interest; fads; oversold non-functional requirements.
   - *Coding*: unnecessary complexity, unreadable code.
   - *Documentation*: missing or vague, possibly protective.
   - Or Chapter 14, *Sharing information wisely* (information used as a perk, withheld, or misinformation).
4. **Separate need from motive.** List the genuine functional and non-functional needs that *could* justify the choice. Draft 3 neutral questions that would reveal whether those needs are real (e.g., "What data volume do we expect in 3 years?", "Which existing systems did we evaluate?", "Who else will be able to maintain this?").
5. **Run the tests.** Chapter 3's four ethical-decision questions (legal? morally acceptable? would I accept it done to me? fine if everyone did it?) plus the Chapter 15 **glass-wall test**: would this hold up if fully transparent?
6. **Stakeholders**: who is affected (the team, users, the organization, future maintainers), and how?
7. **Options with trade-offs**, including the relationship cost and the cost of doing nothing.
8. **Remedies at both levels**:
   - *Individual* (this week): e.g., document and publish the requirement with a timestamp; ask the neutral questions in the design review; follow the coding standard; write the runbook.
   - *Structural* (prevent a repeat): e.g., an independent requirements or architecture review, Conway's Law as a checkpoint, organization-level comparison of alternatives, peer review and code scanning, documentation in the DoD, transparency by default.
9. **Decide who to involve and how to say it** (hand off to `people-skills-sparring-partner` to rehearse).
10. Fill `companions/15-ethics/templates/ethics-decision-worksheet.md` and offer to save it to `context/drafts/YYYY-MM-DD-ethics-<topic>.md`.

## Questions to ask
- What exactly is being proposed or done, and by which role?
- What's the stated reason? What would make that reason true?
- Who benefits, and who bears the cost (now and in maintenance)?
- What does company policy say, if anything?
- What would happen if this were completely visible to everyone?

## Output format
The worksheet, ending with: **Individual remedy · Structural remedy · Who to involve · Next step (date) · Decision: (yours)**.

## Quality check
- [ ] Escalation screen done first.
- [ ] Framed as a practice, without labelling a person.
- [ ] Genuine needs considered before motives were questioned.
- [ ] Four questions and the glass-wall test applied.
- [ ] Both an individual and a structural remedy.
- [ ] The manager makes the decision.
