---
name: devops-maturity-assessment
description: Assess a team's DevOps maturity from the manager's seat across the Chapter 11 areas (configuration and build management, source control, continuous integration, deployment, environments and cloud, monitoring) plus people risk, optionally baseline DORA metrics, and choose the two or three improvements that reduce the most risk.
---

# DevOps maturity assessment

Use this when releases are painful, a pipeline is fragile, one person holds all the deployment knowledge, or you've inherited a team and want to know where it stands. The aim is a short, honest picture and a focused plan, not a tool wish list.

## Steps
1. **Walk the last release end to end.** With the DevOps engineer and a developer, trace a change from commit to production. For each step, note: manual or automated, how long it takes, who can do it, and what went wrong last time.
2. **Score each area 1–4** (1 = ad hoc and manual, 2 = partly automated and person-dependent, 3 = automated and documented, 4 = automated, measured and improved routinely):
   - **Source code management**: one repository strategy, branching agreed, everything versioned (including build and infrastructure scripts).
   - **Configuration and build management**: repeatable builds with a build tool; dependencies managed; anyone can build.
   - **Continuous integration**: every change (or at least nightly) builds and runs unit tests; static analysis (quality, coverage, vulnerabilities); build results visible to dev *and* management.
   - **Deployment**: automated to non-production; production deployment controlled and approval-based, but scripted; rollback or blue-green possible; incremental releases.
   - **Environments and cloud**: environments created by script or as code; the cloud type and topology (private/public/hybrid; SaaS/PaaS/IaaS) suit the need; capacity data-driven; costs understood.
   - **Continuous monitoring**: application and infrastructure monitoring; alerts reach the right people; dashboards used.
   - **People and knowledge**: bus factor for each critical step; runbooks; on-call rotation; shared-resource load.
3. **Baseline delivery performance (🆕 beyond the book).** Estimate the DORA measures for the last two or three months: deployment frequency, lead time for changes, change failure rate, time to restore service. Rough numbers are fine to start; note where you lack data.
4. **Find the riskiest constraint.** Usually it's one of: a bus factor of 1, manual production deploys, no rollback, or invisible build failures. Rank by impact on customers and on the team.
5. **Choose two or three improvements** for the next quarter. For each: the outcome, the first small step, the owner, and how you'll know it worked (a metric or observable change).
6. **Make the case.** Translate into business terms for your director: incidents avoided, recovery time, hours lost to manual builds (Chapter 13 says manual builds can eat 20–30% of a project), key-person risk. Ask for what you need: time, a share of the shared engineer, training.
7. **Review quarterly.** Rescore and update the baseline.

## Questions to ask
- "If you were away for two weeks, could we release? Who would do it, and how?"
- "What's the scariest step in a production deployment?"
- "How do we find out a build broke? How long until someone fixes it?"
- "How long does it take to get a clean test environment?"
- "Can we roll back? When did we last try?"
- "What alerts woke someone up last month? Were they useful?"
- "What do you wish you had time to automate?"

## Output format
Fill `companions/11-devops-infrastructure/templates/devops-maturity-scorecard.md` and save it as `context/drafts/YYYY-MM-DD-devops-maturity.md`: the release walk-through, the area scores with evidence, the DORA baseline (marked estimated where needed), the riskiest constraint, two or three improvements with owners and measures, and a five-line summary for your director.

## Quality check
- [ ] Based on a real release walk-through, not opinions about tools.
- [ ] Every area has a score *and* evidence.
- [ ] People and knowledge risk is assessed explicitly.
- [ ] No more than three improvements, each with a first step, owner and measure.
- [ ] Metrics are team-level only, and estimates are labeled as such.
- [ ] No secrets, credentials or internal hostnames appear in the draft.
- [ ] The summary is in business terms.
