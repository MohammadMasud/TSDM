---
name: estimate-communication
description: Present an estimate to sponsors and stakeholders using ranges, plus-or-minus, confidence levels, documented assumptions, the cone of uncertainty and scope options (Chapter 8, "Software estimation best practices"), and handle pressure such as "just give me a ballpark by Friday".
---

# Estimate communication

The book is blunt: "It is as important to communicate the estimation right as the estimation process itself." Use this when you're about to share an estimate, or when someone is pressing you for a number before you have one.

## Steps
1. **Know your audience and their decision.** Is this a sponsor deciding whether to invest, a customer-facing owner wanting a date, or your director checking budget? Shape the message around the decision.
2. **Locate yourself in the cone.** Say plainly how early it is and what that means for accuracy. If the audience hasn't heard of the cone, explain it in two sentences and, if possible, show your organization's past estimate-vs-actual history.
3. **Pick the format** (the book offers several):
   - A **range**: "between 9 and 14 weeks".
   - **Plus-or-minus** when a single value is demanded: "12 weeks ± 3".
   - **Confidence-based** when the date is fixed: "June 30, with 60% confidence".
   - **Scenarios** with different assumptions.
4. **Offer scope options.** At least two: everything, and the top slice (the book's example is 100 use cases vs the top 80%). It breaks the "everything is required" trap and lets the stakeholder choose, like a GPS offering shortest time or shortest distance.
5. **State assumptions and risks explicitly.** No all-sunny-days plan. Name the top three risks and what each would do to the range.
6. **Say what will narrow the range, and when.** "After the SSO spike next week, I'll come back with a range half this wide." This turns the estimate into a process, not a promise.
7. **Make the ask.** What do you need from them: a scope decision, a dependency, a date to revisit?
8. **Rehearse the pushback.** Prepare answers for "just give me one number", "can't you do it faster?" and "the last team said six weeks".

## Handling "by Friday" and the water-cooler ballpark
- Don't refuse and don't improvise. The book says never fall into the ballpark trap; if forced, attach assumptions and risks.
- Script: "I can give you a range on Friday that's honest about how early we are. It'll be wide. By <date> I can narrow it once we've <resolved unknown>. Which decision do you need Friday's number for?"
- If they want a fixed date, flip it: offer the date with a confidence level, or the scope that fits the date with high confidence.
- Never hand over a number you haven't checked with the people who'll do the work.

## Output format
Fill `companions/08-requirements-estimation/templates/estimate-presentation.md` and save it as `context/drafts/YYYY-MM-DD-estimate-brief-<topic>.md`: a one-page brief (headline range and confidence, scope options, assumptions, risks, what narrows the cone and when, the decision requested) plus a short talk track and three prepared answers to likely pushback.

## Quality check
- [ ] No lone number appears without a range, ± qualifier or confidence level.
- [ ] At least two scope options are offered.
- [ ] Assumptions (including team competency and availability) are listed.
- [ ] The top risks are named, with their effect on the range.
- [ ] There's a date and an action to narrow the cone.
- [ ] The message doesn't tell sponsors what they want to hear at the team's expense.
- [ ] The tone is confident and collaborative, not defensive.
