# Team metrics catalog

<!-- Chapter 14 "Metrics based management": define → correlate → quantify morale → automate → aggregate.
     Outcomes, not surveillance. Never rank individuals. -->

**Team:** **Owner:** **Last reviewed:**

## 1. Goals these metrics serve
<!-- Copy from goal-cascade.md. Any metric that serves none of these gets removed. -->
- T1:
- T2:

## 2. Catalog
| Metric | Goal | Definition (what counts, unit, period) | Source | Automated? | Aggregation (app / team / org) | Expected correlation | Trigger → action |
|---|---|---|---|---|---|---|---|
| Build failure rate | | % of main-branch builds failing per week | CI | ☐ | | ↓ as test coverage ↑ | >10% for 2 weeks → review flaky tests |
| Build time | | Median minutes, commit to artifact | CI | ☐ | | ↓ deploy lead time | |
| Reopened bugs | | % of bugs reopened within 30 days | Tracker | ☐ | | ↓ as unit coverage ↑ | |
| Delivered work | | Stories or features accepted per sprint (100% done only) | Tracker | ☐ | | Planning only, never a comparison | |
| Unit / automated test coverage | | % of lines or branches; % of regression suite automated | CI | ☐ | | ↓ QA bugs, ↓ regression time | Coverage ↑ but QA bugs flat → review test quality |
| Change failure rate 🆕 | | % of deployments causing an incident or rollback | Incident tool + CD | ☐ | | | |
| Team morale | | Pulse average of 2–3 questions (1–5), team only | Survey + 1:1s | ☐ | Team only | | Drop of 0.5 or more → retro topic |

<!-- 🆕 Beyond the book: deployment frequency, lead time for changes, change failure rate and time to restore are the DORA four. -->

## 3. Metrics we deliberately do NOT track
<!-- e.g. hours online, keystrokes, number of breaks, chat counts, lines of code per person -->

## 4. Correlation checks this quarter
| If this improves… | …we expect this to improve | Did it? | So what? |
|---|---|---|---|
| | | | |

## 5. Collection cost
- Time I spend collecting each week: ___ min <!-- aim for under 30 minutes; automate the biggest item first -->
- Next item to automate:

## 6. This week
- **Trend summary (3 lines):**
- **3 questions it raises:**
- **1 action:**
