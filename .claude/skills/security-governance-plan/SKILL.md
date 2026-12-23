---
name: security-governance-plan
description: Build a manager's security governance plan for a product or feature using Chapter 12's four phases (Planning, Execution, Monitoring, Controlling) and CIA goals, with a per-phase checklist, clear responsibilities and a recurring review cadence.
---

# Security governance plan

Use this when a feature touches sensitive data or authentication (SSO is a classic), when you inherit a product with no security plan, or when you want security to stop being an afterthought. The output is a one-page plan, a tollgate checklist and a cadence you can actually keep.

## Steps
1. **Scope and assets.** What product or feature? What are the high-valued assets (personal data, credentials, payment data, admin capabilities)? Who are the users, and where is it exposed (internal network, internet, partners)? Is there a security function or Information Security Officer? Any regulatory context? Keep the depth proportional to the answers.
2. **CIA goals.** For each of Confidentiality, Integrity and Availability, write what it means for *this* product in a sentence.
3. **Planning checklist** (the most overlooked phase):
   - [ ] SMART security goals (specific, measurable, achievable, realistic, time-bound); three to five is plenty.
   - [ ] Tollgates at each SDLC stage, with pass criteria and who signs off.
   - [ ] A threat model sponsored and scheduled: assets → system → threats → categories → ranking; mitigations for high-ranked threats; moderate and low ones documented.
   - [ ] Security artifacts in the development plan (time is budgeted, not squeezed in).
   - [ ] A security test plan and strategy based on the threat model.
   - [ ] Security assumptions documented (who uses it, from where, what it connects to).
   - [ ] A Security Response Plan: roles, contacts, procedures, and the decision rights to shut something down.
4. **Execution checklist:**
   - [ ] Requirements: authentication, authorization and abuse cases written and signed off.
   - [ ] Design: security designed alongside function (encryption, masking, safe frameworks, access logging, data-movement tracing), reviewed before coding starts.
   - [ ] Development: static security analysis in the developer workflow and CI; critical findings block release; dependency hygiene.
   - [ ] Testing: security test cases executed with evidence; passing is a release precondition.
   - [ ] Deployment: OS, platform, network and physical security confirmed with whoever owns infrastructure.
5. **Monitoring checklist:**
   - [ ] Periodic code scans after release.
   - [ ] Access logs (authorized users accessing only what they should) and unauthorized attempts reviewed.
   - [ ] Inbound and outbound data movement and resource anomalies alerted on.
   - [ ] Periodic pen, stress and load tests scheduled.
   - [ ] Automated where possible; a small, visual security scorecard.
6. **Controlling checklist:**
   - [ ] Who can decide to temporarily shut down a function or service, and on what signal.
   - [ ] Patch and fix timelines by severity.
   - [ ] Lessons fed back into goals, tollgates and the threat model.
7. **Assign responsibilities.** For each item: manager, engineering, QA, DevOps, or the security function. The manager owns goals, time, gates and escalation.
8. **Set the review cadence**, for example:
   - Every sprint: new security findings and blocked items (5 minutes in an existing meeting).
   - Each release: tollgate review against the pass criteria.
   - Monthly: monitoring scorecard and access-log review with the security function.
   - Quarterly: threat model and assumptions refresh; patch and pen-test status.
   - After any incident or scope change (e.g., new customer type, internet exposure): re-plan.

## Questions to ask
- "What's the worst thing that could happen with this feature's data, and who would it hurt?"
- "Which assumptions about users or network would break if we grew or changed customers?"
- "Who can shut this down at 2 a.m., and do they know it?"
- "How would we know if an authorized user was accessing more than they should?"
- "Are AI-generated code and suggested dependencies held to the same security checks?"

## Output format
Save to `context/drafts/YYYY-MM-DD-security-plan-<product>.md`, using `companions/12-software-security/templates/security-plan-on-a-page.md`, `security-tollgate-checklist.md` and `security-review-cadence.md`: scope and assets, CIA statements, the four phase checklists with status and owner, and the cadence calendar.

## Quality check
- [ ] Depth matches the assets and exposure.
- [ ] Goals are SMART, not slogans.
- [ ] Every tollgate has pass criteria and a sign-off role.
- [ ] Assumptions are written down.
- [ ] A response plan exists with shutdown decision rights.
- [ ] Monitoring and controlling aren't empty (the usual gap).
- [ ] Every item has an owner, and the cadence fits existing meetings.
- [ ] Legal and compliance involvement is flagged where regulated or personal data is involved.
- [ ] No secrets or live vulnerability details appear in the draft.
