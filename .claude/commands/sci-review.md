---
description: Set up and run a Software Confidence Index (SCI) review at release closure (Chapter 9)
argument-hint: <release name, plus any technical metrics and survey results you have>
---
Use the quality-strategist subagent with the sci-review skill.

Release and data:
$ARGUMENTS

Read context/team-context.md if it exists; otherwise ask whether to use context/examples/team-atlas.md. Agree or confirm the technical and business factors, thresholds and weights (each side sums to 10), mark missing data instead of guessing, point to labs/ch08-quality-strategies in the TPSD companion repo for the arithmetic, and produce the scorecard, a three-line story for the closure meeting, answers to likely skepticism, and actions for the weakest factors. Offer to save it to context/drafts/YYYY-MM-DD-sci-<release>.md.
