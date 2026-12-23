# Release readiness checklist

<!-- Chapter 13. Hold the review 2–3 days before release, while "no-go" is still possible. Each area's owner answers with evidence. Save filled copies to context/drafts/YYYY-MM-DD-release-readiness-<release>.md. -->

**Release:**
**Planned date:**
**Decision-maker(s) (roles):** <!-- the book argues SQA should have real authority here -->
**Attendees (roles):**

| Area | Check | Status (ready / at risk / not ready) | Evidence | Owner |
|---|---|---|---|---|
| Scope | In-scope items traced to requirement IDs; out-of-scope items and deviations communicated | | | |
| Test evidence | Results with evidence; regression confirms rather than discovers | | | |
| Defects | Open defects by severity and priority; none critical | | | |
| SQA recommendation | SQA's go / no-go; any override and who made it | | | |
| Partial testing | If any: confidence statement and who accepted it | | | |
| Security | Security tollgate passed or exceptions accepted | | | |
| Build | Fully automated | | | |
| Deployment | Scripted; rehearsed in a production-like environment | | | |
| Rollback | Rollback or blue-green path **tested** | | | |
| Incremental release | Feature flags / subset rollout possible | | | |
| Monitoring | Alerts and dashboards for new functionality | | | |
| Support | Process documented, reviewed and simulated; support has seen the feature | | | |
| On-call | Named for the first 48 hours; knows the rollback | | | |
| Training / release notes | Ready for end users | | | |
| Communication | Customers, support, sales and leadership informed | | | |

## Risks
| Item | Impact if it goes wrong | Mitigation | Blocker? |
|---|---|---|---|
| | | | |

## Decision
- **Go / go with conditions / no-go:**
- **Conditions:**
- **Decided by (roles), date:**

## First 48 hours
- **Who watches what:**
- **Check-in times:**
- **Rollback trigger (numeric):** <!-- e.g., error rate above X% for 10 minutes -->

## After release
- What did this review miss? <!-- feed back into this checklist -->
