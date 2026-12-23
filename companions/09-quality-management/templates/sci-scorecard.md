# Software Confidence Index (SCI) scorecard

<!-- Chapter 9, "Software Confidence Index (SCI)". Keep factors, thresholds and weights CONSISTENT across releases so the trend means something. The book's equation was a figure; for the arithmetic, use labs/ch08-quality-strategies in the TPSD companion repo or a spreadsheet. Save filled copies to context/drafts/YYYY-MM-DD-sci-<release>.md. -->

**Release:**
**Closure meeting date:**
**Technical : business weighting:** <!-- equal by default; record why if changed -->

## 1. Technical Factors (weights sum to 10)
<!-- Points 1–5 by threshold; 0 if outside the accepted range. Example threshold from the book: defect density under 2 per 1,000 LOC = 5 points. -->
| Factor | Thresholds (1 → 5) | This release's value | Points | Weight |
|---|---|---|---|---|
| Code quality (duplication, unused code) | | | | |
| Defect density | | | | |
| Effective unit-test coverage | | | | |
| Use of design documents and process | | | | |
| Coding standards and vulnerabilities | | | | |
| Load-test benchmark | | | | |
| **Total weight** | | | | **10** |

## 2. Business Factors: end-user survey (weights sum to 10)
| Question (1 = strongly disagree / very dissatisfied, 5 = strongly agree / very satisfied) | Average score | Weight |
|---|---|---|
| All committed features were delivered | | |
| It saves time and simplifies my day-to-day job | | |
| It is easy and intuitive to use | | |
| I'm satisfied with its performance | | |
| I'm satisfied with the IT team's response to problems | | |
| Overall, I'm satisfied with the software | | |
| I'd recommend this IT team to others with similar needs | | |
| **Total weight** | | **10** |

**Survey responses received:** <!-- number; low response = low confidence in this half -->

## 3. Result
| | This release | Previous release | Change |
|---|---|---|---|
| Technical score | | | |
| Business score | | | |
| **SCI** | | | |

**Missing data:** <!-- mark factors with no reliable data instead of guessing -->

## 4. The story for the room (three lines)
1. Headline:
2. What moved it most:
3. Question for the room:

## 5. Actions
| Weakest factor | Action | Owner (role) | By |
|---|---|---|---|
| | | | |

## 6. Trend
| Release | SCI | Note |
|---|---|---|
| | | |
