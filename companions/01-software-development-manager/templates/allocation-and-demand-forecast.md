# Allocation tracker and quarter-ahead demand forecast

<!-- Book: Ch 1 › Hiring management. "Track current allocations of your direct reports in a visual manner" and "Create a forecast of your demand for at least a quarter ahead", with a buffer for ad hoc demand.
     Working spreadsheet: Manager's Aid › Capacity Planning and Project Allocations.xlsx
     https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20and%20Project%20Allocations.xlsx
     Alternative layout: https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Capacity%20Planning%20-%20Alternate%20Template.xlsx
     Use role labels only (for example, "BE-1"), never names. -->

**Team:** ______  **Prepared by:** ______  **Date:** ______  **Forecast quarter:** ______

## Part A: Current allocations
<!-- One row per direct report. The allocations should sum to 100% or less. Over 100% is a burnout and quality risk, so flag it. -->

| Role label | Role | Project / work 1 (%) | Project / work 2 (%) | Other (support, on-call, shared) (%) | Total % | Allocation ends | Single point of failure for |
|---|---|---|---|---|---|---|---|
| *Example: BE-Senior* | *Senior backend* | *Brightpath SSO 60%* | *Billing maintenance 30%* | *Code reviews 10%* | *100%* | *End of Q2* | *Billing module* |
| *Example: DevOps* | *DevOps engineer* | *Task Manager pipeline 50%* | | *Shared with another team 50%* | *100%* | *Ongoing* | *Deployment pipeline* |
| | | | | | | | |
| | | | | | | | |

**Observations:** <!-- Who is over-allocated? Where is the bus factor 1? Which allocations end in the forecast quarter? -->

## Part B: Demand forecast (next quarter, in role-months)
<!-- Build this WITH project managers, the product owner and stakeholders. 1 role-month = one full-time person for one month. -->

| Upcoming work | Requested by | Start | End | Backend | Frontend | QA | DevOps | Other | Confidence (H/M/L) |
|---|---|---|---|---|---|---|---|---|---|
| *Example: Brightpath SSO + reporting* | *Product Owner* | *Month 1* | *Month 3* | *6* | *3* | *2* | *1* | | *M* |
| | | | | | | | | | |
| | | | | | | | | | |
| **Subtotal demand** | | | | | | | | | |
| **Buffer for ad hoc demand (___%)** <!-- The book: keep "some margin of buffer". 10–20% is common, so agree it with your manager. --> | | | | | | | | | |
| **Total demand** | | | | | | | | | |

## Part C: Supply vs. demand
| Skill | Total demand (role-months) | Available supply (role-months) | Gap (+ short / − surplus) |
|---|---|---|---|
| Backend | | | |
| Frontend | | | |
| QA | | | |
| DevOps | | | |

## Gap statement
<!-- 1–3 sentences you could paste into a requisition. Example: "Next quarter we are short ~4 backend role-months after buffer, concentrated on Brightpath SSO. One backend hire starting by Month 2 closes most of the gap and removes the billing bus factor." -->

______

## HR boundaries we will respect
<!-- Book: "Understand the HR hiring process and common practice/norms in your organization. Those are the boundary that you shouldn't cross." -->
- Approval chain for the requisition: ______
- Who screens candidates: ______
- Recruiting system of record: ______
- Rules on offers and references: ______
