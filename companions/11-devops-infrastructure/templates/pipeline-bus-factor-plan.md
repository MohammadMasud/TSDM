# Pipeline bus-factor plan

<!-- For any critical step only one person can do. It is a system risk, not a personal failing. Make the knowledge-holder a teacher and co-designer of the plan. Never paste secrets into this document. Save filled copies to context/drafts/YYYY-MM-DD-bus-factor-<area>.md. -->

**Critical area:** <!-- e.g., production deployment pipeline -->
**Current knowledge-holder (role):**
**Their current load:** <!-- e.g., shared 50% with another team -->
**Target bus factor:** <!-- at least 2; ideally 3 -->
**Learner(s) (roles):**

## 1. Why this matters (in business terms)
<!-- E.g., "A failed deploy waited 3 hours for the one person who could fix it." -->

## 2. Conversation with the knowledge-holder
- Thank them for what they've carried.
- Ask: what's fragile, what do they wish was automated, and what would make sharing easier?
- Agree how their time is protected (including with the other manager, if they're shared).

## 3. Plan
| Week | Activity | Who | Done |
|---|---|---|---|
| 1 | Walk-through recorded or written; learner takes notes | | |
| 2 | Draft runbook (learner writes, holder reviews) | | |
| 3 | Shadowed deploy: holder drives, learner watches | | |
| 4 | Reverse shadow: learner drives, holder watches | | |
| 5 | Learner deploys alone with holder on call | | |
| 6 | Runbook updated; a second learner starts | | |

## 4. Automation to reduce the knowledge needed
<!-- Each manual step moved into the pipeline is knowledge you no longer need to transfer. -->
-

## 5. Runbook checklist
- [ ] Prerequisites and access (how to request, not the secrets themselves)
- [ ] Step-by-step deploy
- [ ] How to verify success
- [ ] How to roll back
- [ ] Who to call and when
- [ ] Known failure modes and fixes

## 6. Done when
<!-- E.g., "Two people other than the holder have each deployed to production unaided, and the runbook was used and updated." -->
