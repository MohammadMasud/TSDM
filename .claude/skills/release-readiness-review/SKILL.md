---
name: release-readiness-review
description: Run a go/no-go release readiness review across the Chapter 13 lifecycle (requirements traceability, test evidence and SQA sign-off, build and deployment automation, incremental release and rollback, operational readiness with training and support, security tollgate) and make the decision and its risks explicit.
---

# Release readiness review

Chapter 13's warning is that crunch time pulls everyone into "hit the date", and the things that protect the release (QA time, test evidence, the operations plan) get dropped. This review is the moment to check them deliberately. Use it a few days before a release, early enough that "no-go" is still an option.

## Steps
1. **Set up the review.** Schedule 30–45 minutes, two to three days before release. Invite the tech lead, QA lead, DevOps, product owner and whoever supports production. Agree up front who makes the call. The book argues SQA should have real authority over release.
2. **Walk the checklist** (`companions/13-art-of-software-development/templates/release-readiness-checklist.md`). For each area, the owner answers ready / at risk / not ready, with evidence:
   - **Scope and requirements**: what's in, traced to requirement IDs; what's out; known deviations communicated.
   - **Test evidence and SQA**: test results with evidence; open defects by severity and priority; regression confirmed (not discovering new bugs); SQA's recommendation. If testing was partial, the confidence statement and who accepted it.
   - **Security**: the security tollgate passed, or exceptions accepted by the right role.
   - **Build and deployment**: automated build; scripted deployment; deployment rehearsed in a production-like environment; a rollback or blue-green path tested.
   - **Incremental release**: can it go out in slices, behind feature flags or to a subset of customers?
   - **Operational readiness**: monitoring and alerts for new functionality; support process documented, reviewed and **simulated**; on-call named; end-user training or release notes ready; support has seen the feature.
   - **Communication**: customers, support, sales and leadership know what's coming and when.
3. **Weigh the risk.** List the "at risk" and "not ready" items. For each: the impact if it goes wrong, the mitigation, and whether it's a blocker.
4. **Decide.** Go / go with conditions / no-go. Record who decided and the conditions (e.g., "go, with export disabled behind a flag until Monday").
5. **Plan the first 48 hours.** Who watches what, when you'll check in, and the rollback trigger.
6. **Close the loop.** After release, note what the review missed and feed it into the checklist.

## Questions to ask
- "If this goes wrong at 9 p.m., who gets the call, and do they know how to roll back?"
- "What does SQA recommend, and is anyone overriding it? Who, and why?"
- "Which part of this release hasn't been tested the way it will be used?"
- "Has support seen this feature? Have we simulated a support case?"
- "Could we release a smaller slice first?"
- "What's the rollback trigger, in numbers?"

## Output format
Save to `context/drafts/YYYY-MM-DD-release-readiness-<release>.md`: the checklist with status and evidence per area, the risk table (impact, mitigation, blocker?), the decision with conditions and decider, the 48-hour watch plan and the rollback trigger.

## Quality check
- [ ] Held early enough that no-go was a real option.
- [ ] Every area has a status *and* evidence, not "should be fine".
- [ ] SQA's recommendation is recorded, along with any override and who made it.
- [ ] Rollback is tested, not just planned.
- [ ] The support process was simulated, or that gap is a recorded risk.
- [ ] The decision, conditions and decider are written down.
- [ ] A 48-hour watch plan with a numeric rollback trigger exists.
