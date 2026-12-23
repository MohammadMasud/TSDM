# Definition of Done (starter)

<!-- Chapter 7: the DoD is the other leg of the team's contract and "should be hanging on every Scrum team's wall". It holds the team-wide (global) acceptance criteria, so they don't have to be repeated in every story. Agree it as a team; tighten it over time. -->

Team: <...>  Agreed on: <...>  Review on: <...>

A user story is **Done** when:

## From the book
- [ ] The software is tested and working in the SQA (QA) environment.
- [ ] All underlying tasks are peer-reviewed and completed.

## Common additions (choose what fits; see also Chapter 6 and Chapter 9)
- [ ] Acceptance criteria are met and verified by the PO.
- [ ] Unit tests are written and passing (the book cites ~80% coverage as the point where the benefit shows).
- [ ] Code is reviewed through a pull request; static analysis and security scans pass.
- [ ] Any deviation from the approved design was raised with the design reviewer.
- [ ] New dependencies (including those suggested by AI coding tools) are reviewed for license, security and maintenance.
- [ ] Non-functional checks relevant to the story are done (performance, accessibility, security).
- [ ] The CI pipeline is green, and the change is deployable.
- [ ] Documentation, release notes or runbooks are updated where needed.
- [ ] Technical debt taken on is logged.
- [ ] The story is closed as soon as its tasks are done, not held for the demo.

## How we use it
- No story is marked Done, or counted in velocity, until every line is checked.
- If we can't meet a line for a good reason, we log it as technical debt and make it visible, never as a hidden functional bug.

> 🆕 Beyond the book: the dependency-review line reflects the use of AI coding assistants, which can introduce libraries quietly.
