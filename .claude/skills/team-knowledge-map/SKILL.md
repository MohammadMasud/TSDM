---
name: team-knowledge-map
description: Build a team skill matrix and knowledge map (Chapter 14 "Collective (Team) knowledge"), find bus-factor-1 areas, and plan pairing, documentation and rotation so no critical knowledge sits with one person. Use when one person is the only one who understands a system, before someone goes on leave or leaves, or when planning cross-training.
---

# Team knowledge map

## Steps
1. **List the areas** that matter: systems and modules (e.g., the deployment pipeline, billing, SSO, the reporting UI), practices (test strategy, incident response, release), domain knowledge (customer contracts, compliance) and soft skills (facilitation, mentoring, stakeholder relations), as the book says, hard *and* soft.
2. **Rate each person × area** on a simple scale. Ideally people rate themselves, then calibrate together: 0 none · 1 can follow with help · 2 can do independently · 3 can teach or own.
3. **Calculate the bus factor** for each area: the number of people at level 2 or above. Flag every area with a **bus factor of 1** (or 0), and add the criticality (how bad it would be if it broke while that person was away).
4. **Spot the imbalances the book warns about**: one person concentrating several critical areas creates a scaling bottleneck *and* an imbalance of influence that makes it harder for you to be equitable.
5. **Plan the spread** for each critical bus-factor-1 area (target: at least 2 within a quarter):
   - Pairing or shadowing on real work (e.g., the next pipeline change done by Wei *with* someone else driving).
   - Documentation as part of the Definition of Done (see Chapter 15's structural remedy).
   - Rotation (on-call, release duty, code-review ownership).
   - Learning time in the sprint (planned, not "spare time").
6. **Frame it respectfully.** Present it to the experts as recognition plus relief ("you'll get to work on new things, and won't be the 2 am call"), not as making them replaceable. The book's Chapter 15 notes that being the only person who can maintain something gets you stuck while others take the next cool project.
7. **Use the matrix for assignment** too: know who's best at what, and balance stretch work with growth goals.
8. **Review it** every quarter, and after anyone joins or leaves.
9. Offer to save to `context/drafts/YYYY-MM-DD-knowledge-map.md`.

## Questions to ask
- Which systems would hurt most if they broke on a holiday weekend?
- Who gets called when they do?
- Who wants to learn what? (Link to coaching plans.)
- Is anyone shared with another team (less capacity to pair)?
- How is knowledge captured today (wiki, runbooks, ADRs)?

## Output format
Fill `companions/14-art-of-management/templates/team-knowledge-map.md`: the skill matrix (areas × role labels), a bus-factor table (area | bus factor | criticality | experts | learners | plan | target date), the conversation plan with each expert, and the review date.

## Quality check
- [ ] Hard and soft skills are both covered.
- [ ] Every bus-factor-1 critical area has a named plan and a date.
- [ ] Plans use real work (pairing, rotation), not just "write docs".
- [ ] The expert's motivation and recognition are addressed.
- [ ] The matrix isn't used for rating or ranking people.
