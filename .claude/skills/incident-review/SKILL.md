---
name: incident-review
description: Facilitate a blameless incident review after a production problem: build the timeline, find contributing causes in systems and decisions (using Chapter 13 and Chapter 9 debugging principles and the lifecycle areas), agree a few owned actions, and share the learning without blaming individuals.
---

# Blameless incident review

Production issues will happen; Chapter 13 says never assume otherwise. What matters is whether the team learns. A blameless review assumes people acted reasonably given what they knew at the time, and looks for the conditions that made the failure possible. Use it within a week of any customer-impacting incident.

## Steps
1. **Prepare.** Name a facilitator (often the manager for the first few; ideally someone not directly involved). Gather facts: alerts, logs, deploy history, chat timestamps. Remove customer personal data. Invite the people involved plus QA, DevOps and the product owner. State in the invite that the review is blameless.
2. **Open with the ground rules.** "We're here to understand how our system, process and conditions allowed this, not who to blame. Everyone acted with the information they had."
3. **Build the timeline together.** Detection → diagnosis → mitigation → resolution. Note *when* and *how* it was detected (monitoring or a customer?), and the time to restore.
4. **Explore what happened, using the debugging principles** from Chapters 9 and 13:
   - What changed before it broke (code, configuration, infrastructure, data, traffic)?
   - Was it a "silly" cause? (The book: the more impactful the bug, the sillier the root cause tends to be.)
   - How did we isolate it? Did we change one thing at a time? Did we see the problem first-hand or rely on secondhand reports?
   - Did we localize the damage to buy time? Did vendor ping-pong slow us down?
5. **Find contributing causes across the lifecycle**, not one "root cause":
   - Requirements and design (an unclear requirement, a missing abuse case)
   - Development and testing (test evidence, the 80/20 automation balance, AI-generated code without review)
   - SQA (was test time squeezed? was partial testing a conscious decision?)
   - Build and deployment (manual steps, no rollback)
   - Release management (big bang vs incremental)
   - Operational readiness (monitoring, alerts, runbooks, support process, on-call)
   - Conditions (time pressure, a single point of failure, handoffs, fatigue)
   Ask "what made this the reasonable thing to do at the time?" instead of "why did you do that?"
6. **Note what went well.** Detection, communication, teamwork. Reinforce it.
7. **Agree a small number of actions** (two to four), each with an owner, a date, and the lifecycle area it strengthens. Prefer actions that change systems (automation, checks, alerts) over "be more careful".
8. **Share the learning.** A short write-up for the team and stakeholders; track actions to completion; revisit in a month. Look for patterns across incidents.

## Phrases that keep it blameless
- "Walk us through what you saw at that point."
- "What information would have helped you then?"
- "What made that the sensible choice under the circumstances?"
- "If someone new joined tomorrow, what would stop them hitting the same thing?"

## Output format
Fill `companions/13-art-of-software-development/templates/incident-review.md` and save it as `context/drafts/YYYY-MM-DD-incident-review-<short-name>.md`: summary and impact, timeline, detection and time to restore, what changed, contributing causes by lifecycle area, what went well, two to four actions with owners and dates, and a follow-up date.

## Quality check
- [ ] No names attached to mistakes; the write-up describes actions and conditions.
- [ ] No customer personal data in the write-up.
- [ ] The timeline includes detection method and time to restore.
- [ ] Contributing causes span more than one lifecycle area.
- [ ] Actions change systems, not just intentions, and each has an owner and date.
- [ ] What went well is recorded.
- [ ] Security or personal-data aspects were handed to the security function, with legal and compliance where needed.
- [ ] The review was not used as a performance process.
