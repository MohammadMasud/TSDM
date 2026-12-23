---
name: ai-use-review
description: Review a management or team use of AI tools for ethical risk (accountability for AI-generated code, AI in performance reviews, team data in prompts, AI features added as a fad) and produce individual and structural remedies plus a team AI-use agreement. Extends Chapter 15 beyond the 2022 edition. Use when someone proposes using AI in people processes, when AI-generated code causes quality friction, or when setting team norms for AI tools.
---

# AI use review

> 🆕 Beyond the book: the 2022 edition predates mainstream AI assistants. This skill applies Chapter 15's principles (transparency, individual plus structural remedies) and Chapter 3's ethical-decision questions to AI.

## Steps
1. **Identify the use case and its category**:
   - **A. AI-generated code**: who is accountable, review depth, tests, licences, security, explainability.
   - **B. AI in people decisions**: performance reviews, ratings, promotions, hiring screens, "productivity" analysis.
   - **C. Data in prompts**: what team, customer or company data is going into which tool.
   - **D. AI in the product**: an AI feature proposed for the system (the Chapter 15 fad warning).
2. **Apply the default positions**, and explain them:
   - **A**: the person who merges owns the code. AI output gets the same review, tests, licence and security scanning as any code. The submitter must be able to explain every line. Huge unexplained AI diffs are the modern "unreadable code" (Chapter 15, *Coding*).
   - **B**: **don't** use AI to rate, rank or write someone's review, or to make hiring or firing judgments, from their data. Risks: bias, privacy, decisions nobody can explain, and lost manager accountability. Acceptable at most: polishing wording you already wrote, de-identified, which you could defend line by line. Check company policy and local law. Involve HR before any AI touches people processes.
   - **C**: no names, health information, pay, protected attributes, investigations, credentials or confidential business data in prompts; only company-approved tools and accounts; role labels and de-identified facts are enough (see `PRIVACY-AND-SAFETY.md`).
   - **D**: question the motive as the book does for ML, AI and blockchain. Require a real use case, a measurable success criterion, an evaluation plan, and a simpler alternative considered.
3. **Run the four ethical questions and the glass-wall test**: "Would the team be comfortable if they saw exactly how AI was used here?"
4. **Remedies**:
   - *Individual*: e.g., disclose AI assistance in PRs; keep PRs small enough to explain; write your review yourself; strip identifiers before prompting.
   - *Structural*: e.g., a team AI-use agreement, PR size limits and tests in the DoD, approved-tools list, code and licence scanning, HR sign-off for any AI in people processes, periodic review of the agreement.
5. **Draft or update the team agreement** with the team (consultation, Chapter 14), using `companions/15-ethics/templates/ai-use-team-agreement.md`.
6. Offer to rehearse the conversation (e.g., with a boss who wants AI-written reviews) via `people-skills-sparring-partner`, and to save to `context/drafts/YYYY-MM-DD-ai-use-<topic>.md`.

## Questions to ask
- Which tool, which account (personal or company-approved), and which data?
- Who is accountable for the output, and who can explain it?
- Could this affect someone's job, pay or reputation?
- What does the company AI policy say?
- What's the simplest non-AI alternative, and why isn't it enough?

## Output format
A short review: category → the risk → the default position → the four questions → individual remedy → structural remedy → agreement clause(s) → who to involve (HR, legal, security) → decision (yours).

## Quality check
- [ ] People decisions are never delegated to AI.
- [ ] No sensitive data in any example prompt.
- [ ] Accountability for code is clearly human.
- [ ] Both individual and structural remedies.
- [ ] HR, legal or security involvement flagged where relevant.
- [ ] Marked as beyond the 2022 book.
