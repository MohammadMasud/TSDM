# Chapter 9 prompts: software quality management

Fill in the `<…>` parts. Use role labels, not names. Works with the `quality-strategist` subagent or its role card.

### 1. Review a test strategy as a manager
**When to use:** your QA lead shares a strategy, or you suspect there isn't one.
```
Here's our test strategy summary: <paste or describe>. Review it from a manager's seat using the Chapter 9 SQA process (strategy, plan, cases, environment, test data, execution, communicating results). Mark each stage strong, partial or missing, and suggest the three most valuable improvements.
```

### 2. Prepare questions for the QA lead
**When to use:** before a 1:1 with QA about quality.
```
I'm meeting my QA lead about <topic>. Give me eight open questions that help me understand risks, environments, test data and empowerment, without sounding like I'm auditing them.
```

### 3. Decide how much testing is enough
**When to use:** the deadline is fixed and the suite can't all run.
```
Release <name> ships <date>. QA needs <x> days and has <y>. Automation level: <none/partial/full>. Changes in this release: <summary>. Is any of it mission-critical or regulated? <yes/no>. Recommend risk-weighted, change-oriented or usage-driven testing (or a mix), explain why, and draft the confidence statement.
```

### 4. Build a risk-weighted list
**When to use:** you chose risk-weighted testing.
```
Help me run a 45-minute brainstorm to risk-rank these functions: <list>. Suggest the risk dimensions to score, how to involve dev, QA, product and a user, and a format for the ranked list with a cut line.
```

### 5. Build a Change-Functionality Impact Matrix
**When to use:** the release touches shared code.
```
These are the changes in this release: <list of changes/components>. These are our main functions: <list>. Help me set up the Change-Functionality Impact Matrix and the questions development and QA should answer together to fill in the X marks.
```

### 6. Use-driven test focus
**When to use:** you have usage data or can survey users.
```
Here's what we know about usage: <analytics/survey/shadowing notes>. Help me pick the top quartile of features to test thoroughly and the rest to smoke-test, and note the risks of this approach.
```

### 7. Write the sign-off note for partial testing
**When to use:** senior management must consciously accept the risk.
```
Draft a short note to <roles> asking them to approve releasing <release> with "QA certified with <x>% confidence". Include what was tested, what wasn't, the residual risks, the alternatives (move date, cut scope, feature flag) and the aftercare plan.
```

### 8. Fix the triage meeting
**When to use:** bugs bounce between dev and QA, and triage is tense.
```
Our triage meetings are <describe>. Using Chapter 9's guidance on communicating test results (evidence, reproduction steps, severity vs priority, preparation), suggest a better agenda, working agreements and a bug-report checklist.
```

### 9. Choose quality metrics wisely
**When to use:** you want a quality dashboard.
```
Suggest a small set of test-progress and quality metrics for my team (e.g., test-case completion, bug-to-requirement ratio, reopen count, severity histogram). For each, say what decision it supports and how it could be misused. No individual rankings.
```

### 10. Prepare an SCI review
**When to use:** release closure is coming.
```
Help me set up a Software Confidence Index for release <name>. Propose technical factors with 1–5 thresholds and weights summing to 10, a seven-question end-user survey with weights summing to 10, and our technical/business weighting given that we're <type of organization>.
```

### 11. Coach the team through a nasty bug
**When to use:** a production bug has the team stuck.
```
We've been stuck on <bug symptoms> for <time>. Using Chapter 9's debugging principles (silly root causes, what changed, one change at a time, localize to buy time, vendor ping-pong), give me questions to ask the team that help without taking over the keyboard.
```

### 12. Set rules for AI-generated code and tests
**When to use:** the team is adopting AI coding tools.
```
My team uses AI coding assistants. Draft working agreements for review and test evidence on AI-generated code and tests that fit our SQA process, plus how we'll notice if quality drops. Keep it fair and non-punitive.
```
