---
name: focus-time-audit
description: Audit a team's recurring meetings and interruptions against Chapter 14 "Developer's Hour vs. Manager's Hour" and "Multitasking myth and truth", measure the longest uninterrupted blocks, and propose a reshuffle that coalesces meetings early or late in the day plus team agreements. Use when developers say they can't get work done, velocity drops without explanation, or your own calendar is fragmenting theirs.
---

# Focus-time audit

## Steps
1. **Collect a typical week** of recurring events for each role (de-identified): standup, refinement, planning, review, retro, 1:1s, design reviews, support rotations, cross-team syncs, and ad-hoc pings. Include time zones for remote people.
2. **Map it** on a grid of days × hours (core hours only). Mark each event and the developer-facing interruptions (support pings, "quick questions", Slack expectations).
3. **Measure** for each role: the longest uninterrupted block each day, and the number of blocks of 2 hours or more per week. Rule of thumb (🆕 beyond the book): developers need several 2–4 hour blocks a week for complex work. Every meeting in the middle of a morning splits it into two short blocks.
4. **Find the fragmenters**: meetings scheduled mid-morning or mid-afternoon, 30-minute gaps between meetings (useless for deep work), meetings that could be written updates, recurring meetings with no decision, and your own drop-ins.
5. **Propose a reshuffle** using the book's rule: **coalesce developer meetings early or late in the day**. E.g., standup plus refinement back-to-back first thing, or 1:1s in the late afternoon, and a "no-meeting" block. Respect remote time zones (rotate the pain).
6. **Address multitasking**: count the work items in progress per developer and the context switches (projects, support, reviews). The book: let developers choose their own level of multitasking, and set **productivity**, not the number of parallel tasks, as the goal. Suggest WIP limits, and protect learning time from multitasking (it doesn't stick in long-term memory).
7. **Draft team agreements**: focus blocks shown in calendars, response-time expectations for chat, how to escalate a real emergency, and the manager's own commitment (no drop-ins during focus blocks).
8. **Plan to measure the effect**: before and after (blocks of 2 hours or more per week, a pulse question "I had enough focus time this sprint", 1–5, and a correlation with delivery or reopened bugs). Re-audit in 2 sprints.
9. Offer to save to `context/drafts/YYYY-MM-DD-focus-time-audit.md`.

## Questions to ask
- Which meetings are mandatory (Scrum events), and which are habit?
- Who is shared with another team (e.g., Wei at 50%) and has two calendars?
- What time zones does the team span? What's the overlap?
- How are interruptions handled today (support, PO questions)?
- Which of these meetings did *you* create?

## Output format
Fill `companions/14-art-of-management/templates/focus-time-audit.md`: the current-week grid, a focus metrics table (role | longest block per day | blocks of 2 h or more per week | WIP), the fragmenters list, the proposed grid, the team agreements and the measurement plan.

## Quality check
- [ ] Each developer role gets several 2-hour-plus blocks per week in the proposal.
- [ ] Meetings are clustered early or late, and remote time zones are considered.
- [ ] Multitasking is handled through WIP and choice, not mandates.
- [ ] The manager's own interruptions are addressed.
- [ ] A before-and-after measurement is planned.
