# Project Management Plan: <project name>

<!-- Chapter 4, Project Planning: the plan says HOW the work will be performed. Right-size it: a small project may need one page per section, or a few bullets. Skipping a section should be a conscious choice. -->

## 1. Approach and SDLC
<!-- Which SDLC (Scrum, iterative, hybrid)? How does project-oriented management (this plan) wrap product-oriented management (the SDLC)? See the methodology-advisor companion if undecided. -->
- SDLC: <...>
- Development team structure: <e.g., Scrum team of 7; see Chapter 7>
- Cadence: <sprint length, release rhythm>

## 2. Scope breakdown (WBS or product backlog)
<!-- Traditional: Work Breakdown Structure. Agile: product backlog of epics and user stories, sized (affinity sizing first, refined later). Estimation detail: Chapter 8. -->
| Deliverable / epic | Components or stories | Size or estimate | Confidence |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

## 3. Timeline plan
<!-- Milestones and, if needed, a Gantt view. Do a critical path analysis: which tasks and people, if late or unavailable, move the end date? -->
| Milestone | Depends on | Target | On critical path? |
|---|---|---|---|
| <...> | <...> | <...> | <Y/N> |

Critical path notes and single points of failure: <...>

## 4. Resource and capacity plan
<!-- Who (by role) is allocated, at what percentage, when. The Manager's Aid "Capacity Planning and Project Allocations.xlsx" can help. Note shared people (e.g., 50% DevOps). -->
| Role | Allocation % | From–to | Notes |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

## 5. Risk management plan
- How risks are identified: <kickoff session, weekly review, anyone can raise>
- Where tracked: <RAID log location>
- Scoring: Likelihood (1–3) × Impact (1–3)
- Responses: avoid, transfer, mitigate, accept / handle head on
- Review cadence: <weekly>

## 6. Change management plan
<!-- "Sweet and simple", but written and circulated. How are changes analyzed, prioritized and resolved? Without it: scope creep, or unhappy customers even when everything is delivered. -->
- Who can request a change: <...>
- How: <change-request.md, ticket type>
- Who analyzes impact: <...>
- Who decides, and within what threshold: <e.g., PO decides within a sprint's capacity; sponsor decides on date or budget changes>
- How decisions are communicated: <...>

## 7. Communication plan
<!-- Chapter 4 minimum: status artifact and frequency, how risks are communicated, channels, escalation mechanism and contacts. -->
| Audience | What | Format | Frequency | Owner |
|---|---|---|---|---|
| Sponsor | Status (RAG) | weekly-status-rag.md / deck | Weekly | <...> |
| Team | Plan, risks, decisions | Standup, wiki | Daily / as needed | <...> |
| Customer | Demo, milestones | Sprint review | Per sprint | <...> |

- Risk communication: <...>
- Channels: <chat, email, wiki, meetings>
- Escalation path: <role → role → role, with expected response time>

## 8. Quality approach
<!-- Testing is the project's quality management (Chapter 9). Reference the test strategy. -->
<...>

## 9. Implementation and support
<!-- Implementation plan, production support plan in place before rollout, automated monitoring. -->
<...>
