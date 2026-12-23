# Security review cadence

<!-- Chapter 12: monitoring never stops, and controlling feeds back into planning. Fit these into meetings you already have. -->

**Product:**
**Owner of this cadence (role):** <!-- usually the manager -->

| When | Where (existing meeting) | What we review | Who | Output |
|---|---|---|---|---|
| Every sprint | <!-- e.g., sprint review, 5 min --> | New scanner findings; blocked security items; any tollgate coming up | Team | Items added to backlog |
| Every release | <!-- release readiness --> | Tollgate pass criteria; exceptions | Team, QA, security function | Pass / exception record |
| Monthly | <!-- 30 min with security --> | Access logs (authorized and unauthorized attempts); data-movement anomalies; resource anomalies; security scorecard trend | Manager, tech lead, security function | Actions with owners |
| Quarterly | | Threat model and assumptions refresh; patch status; pen / stress / load test results and schedule | Manager, tech lead, security function | Updated threat model and plan |
| On trigger | — | After an incident, a new customer type, new exposure (e.g., internet access), or a major architecture change | As needed | Re-planned goals and gates |

## Security scorecard (visual, kept small)
| Measure | Target | This month | Trend |
|---|---|---|---|
| Open critical findings | 0 | | |
| Open moderate findings | | | |
| Security test pass rate | 100% | | |
| Mean time to patch critical | | | |
| Unauthorized-access alerts investigated | 100% | | |
<!-- Quantifying can create a false sense of security. Treat the scorecard as a conversation starter. -->

## Next quarterly review date:
