# Itemized team budget (direct, indirect, contingency)

<!-- Book: Ch 1 › Budgeting and Forecasting. Itemize each direct cost and its rate ("lump sum accounting can lead to inefficiency"). Track indirect costs at a high level. Add strategic costing (a cushion on variable rates) and an explicit rainy-day fund of about 10%.
     Working spreadsheet: Manager's Aid › Project Cost Estimation Template.xlsx
     https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/Project%20Cost%20Estimation%20Template.xlsx
     ⚠️ PRIVACY: use BLENDED ROLE-LEVEL rates (from finance or HR), never an individual's salary. Do not paste real compensation into any AI tool.
     The example numbers are ILLUSTRATIVE, for fictional Team Atlas (budget of $1.45M for the year). Replace them with your own. -->

**Team / project:** ______  **Budget type:** ☐ Managing a given budget ☐ Forecasting the budget needed  **Period:** ______  **Owner:** ______  **Version / date:** ______

## 1. Direct costs: people (role-level blended rates)
| # | Role | FTE | Blended monthly rate | Months | Annual cost | Variable? (cushion %) | Notes |
|---|---|---|---|---|---|---|---|
| 1 | *Senior backend developer* | *1* | *$14,000* | *12* | *$168,000* | *No* | |
| 2 | *Backend developer* | *1* | *$12,000* | *12* | *$144,000* | *No* | |
| 3 | *Frontend developers* | *2* | *$11,500* | *12* | *$276,000* | *No* | |
| 4 | *QA engineer* | *1* | *$10,500* | *12* | *$126,000* | *No* | |
| 5 | *DevOps engineer (50% shared)* | *0.5* | *$13,000* | *12* | *$78,000* | *No* | *Other 50% charged to another team* |
| 6 | *Product Owner* | *1* | *$12,000* | *12* | *$144,000* | *No* | |
| 7 | *New backend hire (open req)* | *1* | *$12,000* | *8* | *$96,000* | *Yes (start date)* | *Assumes start in Month 5* |
| | **People subtotal** | | | | **$1,032,000** | | |

## 2. Direct costs: contractors, vendors, consultants
| # | Item | Unit | Rate | Quantity | Annual cost | Variable? | Notes |
|---|---|---|---|---|---|---|---|
| 8 | *Contract backend developer* | *contractor-month (160 h)* | *$16,000 ($100/h)* | *6* | *$96,000* | *Yes* | *Bridge until the new hire ramps up* |
| 9 | *SSO integration consultant* | *fixed fee* | *$20,000* | *1* | *$20,000* | *No* | *Brightpath SSO* |
| 10 | *Third-party penetration test* | *engagement* | *$25,000* | *1* | *$25,000* | *No* | *Before the SSO launch* |
| | **Contractors and vendors subtotal** | | | | **$141,000** | | |

## 3. Direct costs: software, hardware, cloud, training
| # | Item | Unit | Rate | Quantity | Annual cost | Variable? | Notes |
|---|---|---|---|---|---|---|---|
| 11 | *IDE and dev tool licenses* | *seat-month* | *$50* | *8 × 12* | *$4,800* | *No* | |
| 12 | *Monitoring / APM* | *month* | *$1,500* | *12* | *$18,000* | *Yes (usage)* | |
| 13 | *AI coding assistant* 🆕 | *seat-month* | *$40* | *8 × 12* | *$3,840* | *Yes* | *Only if approved by company AI policy* |
| 14 | *Laptops (new hire + replacement)* | *unit* | *$2,500* | *2* | *$5,000* | *No* | |
| 15 | *AWS (all environments)* | *month* | *$6,000* | *12* | *$72,000* | *Yes (usage)* | *Reporting dashboard adds load* |
| 16 | *Training and conferences* | *person* | *$1,500* | *8* | *$12,000* | *No* | *Supports career development plans* |
| | **Software, hardware, cloud, training subtotal** | | | | **$115,640** | | |

**Total direct costs (1 + 2 + 3): $1,288,640**

## 4. Indirect costs (track at a high level)
<!-- Overhead such as utilities, real estate, inflation adjustments and company bonuses. You usually don't manage these, so record what finance allocates to you. -->
| Item | Amount | Source |
|---|---|---|
| *Allocated overhead (from finance)* | *$32,496* | *Finance allocation* |

## 5. Contingency (rainy-day fund)
| Basis | % | Amount |
|---|---|---|
| *Total direct costs* | *10%* | *$128,864* |
<!-- The book: the contingency "may be the first to be cut", but it makes you more conscious of spending and shows management maturity. Keep it as an explicit line, never hidden in rates. -->

## 6. Summary
| Line | Amount |
|---|---|
| Direct costs | *$1,288,640* |
| Indirect costs | *$32,496* |
| Contingency (10% of direct) | *$128,864* |
| **Total budget** | ***$1,450,000*** |

## 7. Resourcing scenarios for senior management
<!-- The book: "present different scenarios for resourcing and their associated costs to your senior management." -->
| Scenario | Annual cost | Delta vs. plan | Delivery impact | Risk |
|---|---|---|---|---|
| *A. Plan as above* | *$1,450,000* | *$0* | *SSO and reporting by end of next quarter* | *Bus factor on pipeline and billing remains until the hire ramps up* |
| *B. No contractor; hire starts Month 3* | *$1,378,000* | *−$72,000* | *Slower for ~2 months* | *Depends on hiring speed* |
| *C. Two contractors all year, no hire* | *$1,642,000* | *+$192,000* | *Fast short term* | *Knowledge leaves with contractors; over budget* |

## Assumptions
<!-- Scenario deltas hold the contingency and indirect lines constant, for simplicity. -->
- ______
- ______
