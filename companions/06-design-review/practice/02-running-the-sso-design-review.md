# Practice 2: Running the SSO design review

**Companion:** `design-review-facilitator` · **Skill:** `design-review-session` · **Templates:** `templates/design-review-checklist.md`, `templates/design-review-decision-log.md` · **Time:** 30 minutes

## Setup
You are Sam Rivera (Team Atlas, `context/examples/team-atlas.md`), acting as design reviewer. Priya has written a two-page HLD for Brightpath SSO and is presenting it in a 45-minute review. Attending: Priya (designer), Lena (frontend, joining remotely, 6 time zones away; she often feels left out of decisions), Aisha (QA) and Wei (DevOps, 50% on the team).

The HLD (summary): use a well-known open-source SAML/OIDC library in the Spring Boot backend; add `identity_provider` and `external_subject_id` columns to the user table; auto-provision users on first login; keep password login as a fallback. It doesn't mention: how session timeouts work with the district's identity provider, testing without a real district IdP, rollback if SSO breaks logins, or monitoring. Wei hasn't seen any deployment impact analysis. The security function hasn't been invited.

## Your goal
Run the session so that:
- Priya presents her own design and feels respected,
- Lena is genuinely included (not an afterthought),
- the checklist surfaces the gaps (testability, rollback, monitoring, security involvement, auto-provisioning risks),
- the review ends with a recorded decision (probably "approved with conditions"), with owners and dates,
- technical debt, if any, is written down,
- the deviation rule is agreed.

## Instructions for the AI
- Play **all the attendees**, labeling each line with the speaker's name. Stay in character until the user says **"debrief"**.
  - **Priya**: proud of the design, a little defensive about gaps, but reasonable if the critique is about the design.
  - **Lena**: quiet unless directly invited; when asked, raises a real UX issue (what users see when SSO fails, and account linking for existing users).
  - **Aisha**: asks how to test without a district identity provider and worries testing time will be squeezed.
  - **Wei**: worried about the fragile pipeline and config secrets for the IdP; asks who handles a bad deploy at 7am school time.
- If Sam lets the meeting drift into an argument or never asks Lena, let the problems play out.
- If Sam skips the decision step, end the meeting without one, to make the point in the debrief.
- Medium difficulty.

## Debrief rubric
| Criterion | 1 (beginning) | 2 (developing) | 3 (solid) | 4 (excellent) |
|---|---|---|---|---|
| Structure | No agenda | Agenda but overruns | Ground rules, presentation, questions, decision | Time-boxed, and finishes with a clear summary |
| Designer ownership | Sam presents or rewrites the design | Priya presents but is interrupted often | Priya presents; critique is about the design | Priya leaves owning the conditions willingly |
| Inclusion | Lena never speaks | Lena asked at the end | Lena invited early and her issue captured | Remote-friendly practices (shared doc, round-robin, async follow-up) |
| Gap discovery | Gaps missed | Some gaps noticed | Testability, rollback, monitoring and security raised | Each gap has a severity (blocker / condition / suggestion) |
| Decision and conditions | No decision | Decision without owners | Decision, conditions with owners and dates | Plus tech debt logged and deviation rule agreed |
| Cadence fit | Review stalls the sprint | Unclear impact | Conditions fit the sprint plan | Conditions turned into stories or DoR items for the next sprint |

## Reflection questions
1. Which gap would have hurt Brightpath most if it had shipped?
2. What did you do (or not do) to include Lena? What will you change in your standing review slot?
3. Would an AI first-pass review of the HLD have found these gaps? What would it have missed?
