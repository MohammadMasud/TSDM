---
name: budget-and-forecast
description: Use when a software development manager must build, manage, or defend a team or project budget: itemize direct costs, track indirect costs at a high level, add strategic costing and a ~10% rainy-day contingency, present resourcing scenarios to senior management, or prepare a recovery plan for an overrun. Grounded in TSDM Chapter 1, "Budgeting and Forecasting".
---

# Budget and forecast

Book grounding: Chapter 1 › *Budgeting and Forecasting*. Templates: `itemized-budget.md` and `budget-variance-plan.md` in `companions/01-software-development-manager/templates/`.

## Steps
1. **Name the budget type.** The book distinguishes (a) **managing a given budget** from (b) **forecasting the budget needed** for the deliverables. Ask which one applies, or both.
2. **Privacy first.** Ask the user to use **blended role-level rates** (for example, "Senior BE, blended $/hr") and never individual salaries. If a real person's pay is shared, ask them to replace it.
3. **Itemize direct costs, granularly.** Fill `itemized-budget.md` with one line per cost item, never a lump sum. Cover engineer rates × hours or months, contractors, software licenses, hardware (laptops, servers, storage), cloud, and third-party vendor or consultant fees. Include the unit, the rate, the quantity, the months and the owner.
4. **Note indirect costs.** These are overhead such as utilities, real estate, inflation adjustments and company bonuses. Record whatever allocation finance gives you, and track it at a high level only.
5. **Apply strategic costing.** Ask which rates or quantities are variable (contractor rates, cloud usage, an FX rate), and add a cushion to those lines.
6. **Add the rainy-day fund** as its own explicit line, about **10%** of the total (or whatever the organization accepts). Explain the book's point: it may be the first line cut, but it signals maturity, and building it keeps you spending consciously.
7. **Build scenarios** for senior management. Do at least two, and three is better (for example, "as is", "reduce contractors", "convert a contractor to an FTE"). Show the cost, the delivery impact and the risk of each.
8. **If there's an overrun,** fill `budget-variance-plan.md`:
   - the variance by line (forecast vs. actual or projected) and the root cause of each;
   - recovery options with savings, delivery impact and risk;
   - the recommendation and the asks;
   - the tracking cadence.
   Lead with the number, the cause and the plan. No surprises.
9. **Prepare the conversation.** Draft a 5-sentence opener for the meeting with the manager's manager, and offer a rehearsal (practice scenario `02-budget-overrun-conversation-with-dana.md`).

> 🆕 Beyond the book: Budget AI tooling (coding assistants, LLM API usage) as its own direct-cost lines, with per-seat or usage-based rates. Usage costs are variable, so give them a cushion. Check that the tools are approved before budgeting for them.

## Questions to ask
- Is this a given budget to manage, or a forecast to request?
- What period, and what does finance count as direct vs. indirect for your team?
- Which lines are the most variable or uncertain?
- What is driving the variance, and is it one-off or structural?
- What would leadership care about most: total spend, delivery date or risk?

## Output format
1. Itemized direct-cost table with subtotals, then the indirect line(s), the contingency line and the total.
2. Scenario comparison table (scenario, annual cost, delta, delivery impact, risk).
3. For an overrun: variance table, recovery options, recommendation, and a 5-sentence opener.

Save to `context/drafts/YYYY-MM-DD-budget-<topic>.md`.

## Quality check
- [ ] No lump sums: every direct cost has a unit, a rate and a quantity.
- [ ] Rates are blended or role-level, with no individual compensation.
- [ ] The contingency is an explicit line with its percentage stated.
- [ ] There are at least two scenarios, each with cost, impact and risk.
- [ ] The overrun plan names root causes, not just numbers.
- [ ] The totals add up. Re-check the arithmetic.
