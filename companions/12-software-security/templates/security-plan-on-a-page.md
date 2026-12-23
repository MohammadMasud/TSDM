# Security plan on a page

<!-- Chapter 12, "Planning" phase. Depth should match the assets and exposure. No secrets or live vulnerability details. Save filled copies to context/drafts/YYYY-MM-DD-security-plan-<product>.md. -->

**Product / feature:**
**High-valued assets:** <!-- e.g., student records, credentials, admin functions -->
**Users and exposure:** <!-- internal network / internet / partner integrations -->
**Security function / ISO contact (role):**
**Regulatory or contractual context:** <!-- if any: involve legal and compliance -->

## CIA goals
| Goal | What it means for this product |
|---|---|
| Confidentiality | |
| Integrity | |
| Availability (incl. usability, throughput, completeness) | |

## SMART security goals (3–5)
1.
2.
3.

## Tollgates
<!-- See security-tollgate-checklist.md for detail. -->
| SDLC stage | Pass criteria | Sign-off role |
|---|---|---|
| Requirements | | |
| Design | | |
| Development | | |
| Testing | | |
| Deployment | | |

## Threat model summary
- **Session date / facilitator (role):**
- **Top-ranked threats and mitigations:**
  | Threat | Rank | Mitigation | Owner |
  |---|---|---|---|
  | | | | |
- **Documented moderate and low threats:** <!-- link or list; kept ready for quick response -->

## Security assumptions
<!-- Who uses it, from where, over what network, connected to what. What would trigger re-evaluation? -->
| Assumption | Re-evaluate if… |
|---|---|
| | |

## Security Response Plan essentials
- **Response lead (role):**
- **Who can temporarily shut down a function or service:**
- **Escalation path (roles):**
- **Where the full plan lives:**

## In the development plan
- [ ] Threat model time budgeted
- [ ] Security requirements and abuse cases in the backlog
- [ ] Security test plan and strategy
- [ ] Static analysis in developer workflow and CI

**Review cadence:** see security-review-cadence.md
