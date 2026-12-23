---
name: sci-review
description: Run the Software Confidence Index (SCI) conversation at release closure (Chapter 9): agree technical and business factors, thresholds and weights, gather the data and survey, compute or estimate the index, and turn the closure meeting from vague opinions into a measurable discussion and a trend.
---

# SCI review at release closure

The book's picture: a closure meeting where everyone answers "how have we done?" from their own corner, so nothing is comparable. The SCI gives the room one number to start from, then lets interested groups drill down. Use this before a release-closure or retrospective meeting, or when setting up SCI for the first time.

## Steps
1. **Agree the factors once, organization-wide** (or at least team-wide), so releases compare over time:
   - **Technical Factors**, e.g., code quality (duplication, unused code), defect density, effective unit-test coverage, use of design documents and process, coding standards and vulnerabilities, load-test benchmark. Each gets thresholds that map to points 1–5 (0 if outside the accepted range) and a weight; weights sum to 10.
   - **Business Factors**: an end-user survey. The book's sample questions: features delivered as committed; time saved; ease of use; performance satisfaction; IT team responsiveness; overall satisfaction; likelihood to recommend. Each is 1–5 with a weight; weights sum to 10.
   - **Technical vs business weighting**: equal by default. A software company may weight technical higher; a non-software organization may weight business and UX higher. Decide deliberately and write it down.
2. **Collect the data.** Technical figures from the tools (static analysis, coverage, defect tracker, load tests). Send the survey to real end users, with enough time to respond.
3. **Score each factor** against its thresholds and apply the weights. For the arithmetic, use the SCI calculator in `labs/ch08-quality-strategies` of the TPSD companion repo, or a simple spreadsheet. Don't invent precision: if a factor has no data, say so and mark it rather than guessing.
4. **Prepare the story.** Headline SCI, change from last release, the two factors that moved it most, and one question for the room.
5. **Run the meeting.** Open with the number ("SCI was 72, down from 78"), then let each group drill into its factor. Keep it about the release and the process, not individuals.
6. **Agree actions** that target the weakest factors, with owners. Set a goal for the next release's SCI if the team wants one.
7. **Record the trend.** The index is most useful over time. Keep a running table of releases.

## Handling skepticism (the book's own answers)
- "Creative work can't be measured." The SCI measures the delivered software and the users' experience, not people's creativity, and the author opposes measuring developers by lines of code.
- "A few factors can't capture it all." Neither does GDP, yet it's useful because the same high-impact factors are used consistently over time.
- Add your own: the SCI starts a conversation; it doesn't replace it.

## Questions to ask
- "Which factors do we actually have reliable data for today?"
- "Do our users and our engineers agree on what 'good' looked like this release?"
- "What would move the SCI five points next release?"

## Output format
Fill `companions/09-quality-management/templates/sci-scorecard.md` and save it as `context/drafts/YYYY-MM-DD-sci-<release>.md`: factor tables with value, points and weight; the technical, business and overall scores; the trend; a three-line story for the meeting; and actions with owners.

## Quality check
- [ ] Factors, thresholds and weights are the agreed, consistent set (weights sum to 10 on each side).
- [ ] The survey went to real end users.
- [ ] Missing data is marked, not guessed.
- [ ] The headline comes with a trend and the top movers.
- [ ] Actions target the weakest factors and have owners.
- [ ] No factor or discussion ranks individual developers.

> 🆕 Beyond the book: if the team leans on AI coding tools, consider a technical factor such as "share of AI-assisted changes with full review and test evidence", and watch whether defect density shifts in AI-heavy areas. Use it to improve the review process, never to police individuals.
