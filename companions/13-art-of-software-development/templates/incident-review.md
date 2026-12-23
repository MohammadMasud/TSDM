# Blameless incident review

<!-- Chapters 13 and 9. Describe actions and conditions, not blame. No customer personal data. Not a performance process. If security or personal data is involved, involve the security function, legal and compliance. Save filled copies to context/drafts/YYYY-MM-DD-incident-review-<short-name>.md. -->

**Incident:** <!-- short name -->
**Date and duration:**
**Customer impact:** <!-- who was affected and how, without personal data -->
**Facilitator (role):**
**Participants (roles):**

> Ground rule: everyone acted reasonably given what they knew at the time. We're looking for the conditions that made this possible.

## 1. Timeline
| Time | What happened / what we saw | Source |
|---|---|---|
| | | |
- **Detected by:** monitoring / customer / team member
- **Time to detect:**
- **Time to restore:**

## 2. What changed before it broke?
<!-- Code, configuration, infrastructure, data, traffic, vendor. -->

## 3. How we diagnosed and mitigated
- Did we see the problem first-hand or rely on secondhand reports?
- Did we change one thing at a time?
- Did we localize the damage to buy time?
- Any vendor ping-pong?

## 4. Contributing causes by lifecycle area
| Area | Contributing condition | Evidence |
|---|---|---|
| Requirements and design | | |
| Development and testing | | |
| SQA (time squeezed? conscious decision?) | | |
| Build and deployment | | |
| Release management | | |
| Operational readiness (monitoring, runbooks, support, on-call) | | |
| Conditions (time pressure, single points of failure, handoffs, fatigue) | | |

## 5. What went well
-

## 6. Actions (2–4; change systems, not intentions)
| Action | Lifecycle area | Owner (role) | Due |
|---|---|---|---|
| | | | |

## 7. Sharing and follow-up
- **Shared with:**
- **Follow-up review date:**
- **Similar past incidents?** <!-- patterns matter more than any single incident -->
