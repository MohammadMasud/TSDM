# Chapter 3: People Skills of a Manager · People-Skills Sparring Partner

> A coach **and** a role-play partner for the hardest part of the job: conversations with people. Prepare with it, then rehearse with it playing your developer, peer, Product Owner or boss, and get scored when you type **"debrief"**.

## The chapter in brief
- **The manager's toolbox.** People skills are standard, but knowing their vocabulary lets you choose the right tool (a drill, not a hammer) and measure your improvement. *(chapter introduction)*
- **Think and decide well.** Critical thinking: blur out the person, triangulate sources, check your biases. A six-step decision framework, and four strategies: **data-driven**, **intuition-driven** (only with deep domain experience and the humility to admit you were wrong), **hybrid** and **ethical**. Use **pre-announcement influence** so decisions don't land like a bombshell. *(Critical Thinking; Effective Decision Making)*
- **Motivate and communicate.** Motivation is like salt: neither too little nor too much. Verbal and written communication are companions; move a chat to a conversation after 3–5 replies, and always summarize. *(Motivating; Effective Communication)*
- **Negotiate, resolve conflicts, delegate.** Negotiation must be mutually beneficial: prepare a bottom line and BATNA, and put the relationship first. In conflicts, bring both parties to the same table and decide in three parts against the company goals; **never delegate conflict resolution**. Delegate the Goldilocks amount, with the goal, timeline and success criteria in writing. *(Effective Negotiation; Managing conflicts; Effective Delegation)*
- **Listen, empathize, give feedback.** Effective listening has a structure (listen, respond, follow through). Emotional intelligence and **second-order thinking** look past the immediate impact. Constructive feedback needs trust first, then the **Sandwich**. *(Effective Listening; Emotional Intelligence and Second-Order thinking; Constructive Feedback Essentials)*
- **Enable creativity and influence.** Do not micromanage, ever. Recognition comes before money. Influence courageously by framing ideas as company goals → team goals → customer outcome. *(Fuel Innovation and Creativity; Influence Courageously)*
- **Meetings, networks, growth.** Plan a **GREAT** meeting (Goal oriented, Right people, Expectations clarified, Agenda in advance, Time sensitivity). Build non-transactional relationships (Conway's Law means they shape your architecture). **Mentoring** (they own the direction) differs from **coaching** (jointly owned, with SMART goals). *(Facilitation and effective meetings; Networking and building Relationships; Mentoring; Coaching)*
- **Remote and matrix realities.** Remote etiquette, written-first norms and deliberate "water cooler moments"; most software organizations are a matrix of functional and project lines. *(Managing Working Remote; Project and Organization)*

## What this companion helps you do
- Choose the right toolbox skill for a situation, and prepare in minutes.
- **Rehearse** a hard conversation with an AI that stays in character and adjusts difficulty (easy, realistic or tough).
- Get an honest **debrief**: a 1–4 rubric score, your own lines quoted back, and better alternatives.
- Draft feedback, mediation plans, negotiation sheets, delegation plans, decision records, meeting plans, remote agreements and coaching plans.

## Start it
**In Claude Code**
- Subagent: *"Use the people-skills-sparring-partner subagent. Use Team Atlas. I need to talk to Marcus about his missed standups."*
- Slash commands:
  - `/role-play priya-wanted-your-job tough`: rehearse; type `debrief` to get scored.
  - `/one-on-one-prep Marcus, output dropped for 2 months`
  - `/feedback Tomás, large AI-generated PRs without tests`
  - `/conflict-mediation Priya and Tomás, public code-review clash`
  - `/negotiation-prep Jordan, CSV export mid-sprint`
  - `/delegate my week: hiring loop, SSO design, sprint reports, on-call`
  - `/decision-record whether to require a design review before SSO coding`
- Skills used: `role-play-conversation`, `feedback-conversation`, `conflict-mediation`, `negotiation-prep`, `delegation-plan`, `decision-record` (in `.claude/skills/`).

**In ChatGPT, Gemini, Copilot or another assistant**: paste [the role card](../../role-cards/people-skills-sparring-partner.md) as custom instructions, then paste a practice scenario from below.

Agent definition: [people-skills-sparring-partner](../../.claude/agents/people-skills-sparring-partner.md)

## Example session
> **You:** `/role-play marcus-output-drop realistic`
>
> **Companion:** Setup: I'll play Marcus, a backend developer whose output has dropped for two months. Your goal: understand before judging, share facts kindly, and agree a supportive next step. Difficulty: realistic. Type **pause** for a hint, **debrief** to stop. Starting now.
>
> **Marcus:** *(camera on, looks tired)* Hey. You wanted to chat?
>
> **You:** Thanks for making time. I've noticed you've missed a few standups and the last couple of PRs took longer, so I wanted to check in.
>
> **Marcus:** Yeah… I've just been busy. I'll catch up.
>
> **You:** I'm not worried about catching up right now. I'm more interested in how you're doing. How are things going for you lately?
>
> **Marcus:** *(pause)* Honestly? There's some stuff going on at home. It's been a lot.
>
> **You:** debrief
>
> **Companion:** **Out of character. Debrief: Marcus's drop in output, realistic.**
> | Criterion | Score | Evidence (your words) |
> |---|---|---|
> | Opening and safety | 2 | "I've noticed you've missed a few standups…": you led with the problem before the purpose. |
> | Facts, not labels | 3 | Specific and neutral, with no labels. |
> | Listening and silence | 3 | You let "I'll catch up" pass and asked again, gently. |
> | Privacy and boundaries | 4 (so far) | You didn't probe after "stuff at home". |
> | Agreed next step | 1 | You stopped before a next step. |
>
> **Better line:** You said: "I've noticed you've missed a few standups…" → Try: "This is just a check-in. Nothing formal. I'd like to hear how things are going for you, and then share a couple of things I've noticed." *(Effective Listening: set the structure first.)*
> **Next rep:** run it again and get to a supportive next step, such as flexible hours for two weeks, a lighter sprint load, pointing to the employee-assistance program, and a check-in date.

## Templates
| Template | Use it for |
|---|---|
| [one-on-one-agenda.md](templates/one-on-one-agenda.md) | A 1:1 agenda and notes (listening structure plus the three Chapter 14 areas) |
| [feedback-prep.md](templates/feedback-prep.md) | Constructive feedback: prerequisites, SBI facts, Sandwich script |
| [conflict-mediation-plan.md](templates/conflict-mediation-plan.md) | Joint meeting and three-part decision |
| [negotiation-prep-sheet.md](templates/negotiation-prep-sheet.md) | Interests, range, bottom line, BATNA, options |
| [delegation-matrix.md](templates/delegation-matrix.md) | What to keep, what to delegate, hand-off briefs |
| [decision-record.md](templates/decision-record.md) | Problem, strategy, options, ethical check, pre-announcement plan |
| [meeting-facilitation-plan.md](templates/meeting-facilitation-plan.md) | A GREAT meeting, plus the summary |
| [remote-working-agreement.md](templates/remote-working-agreement.md) | Remote etiquette, written-first norms, water-cooler moments |
| [coaching-mentoring-plan.md](templates/coaching-mentoring-plan.md) | Mentoring vs coaching, SMART goals, GROW questions |
| [networking-map.md](templates/networking-map.md) | Relationships, reciprocity, Conway's Law check |
| [motivation-plan.md](templates/motivation-plan.md) | Observe → empathize → commit → execute → monitor → tune |

## Practice
Each scenario uses the fictional [Team Atlas](../../context/examples/team-atlas.md) and has a 1–4 debrief rubric. Run with `/role-play <file-name> [easy|realistic|tough]`.

| Scenario | Skills practiced |
|---|---|
| [Priya wanted your job](practice/priya-wanted-your-job.md) | Listening, emotional intelligence, mentoring |
| [Marcus's drop in output](practice/marcus-output-drop.md) | Listening, feedback, privacy boundaries |
| [Mediating the Priya/Tomás code-review clash](practice/mediate-code-review-clash.md) | Conflict management |
| [Lena feels excluded while remote](practice/lena-remote-exclusion.md) | Managing remote work |
| [Negotiating with Jordan over mid-sprint scope](practice/negotiate-mid-sprint-scope.md) | Negotiation |
| [Pushing back on Dana about the deadline](practice/push-back-on-deadline.md) | Influencing up, data-driven argument |
| [Coaching Tomás](practice/coach-tomas.md) | Coaching, SMART goals, motivation |
| [Running a meeting that's going off the rails](practice/meeting-off-the-rails.md) | Facilitation (GREAT) |

> 🆕 Beyond the book: practicing with an AI is a low-stakes way to build the "second nature" the book says effective listening needs. Rehearse the *moves*, not a script, and always debrief.

## Related companions
- [`transition-coach`](../00-intro-transition/) (Introduction): the shift from peer to manager, and the first 90 days.
- [`leadership-advisor`](../02-manager-as-leader/) (Chapter 2): vision, strategic influence.
- [`manager-ops-partner`](../01-software-development-manager/) (Chapter 1): performance reviews, hiring, rewards, firing.
- [metrics-goals-advisor](../14-art-of-management/README.md) (Chapter 14): trust, consultation, goals, focus time.
- [ethics-sounding-board](../15-ethics/README.md) (Chapter 15): when the question is "is this right?"
- [chief-of-staff](../../.claude/agents/chief-of-staff.md): if you're unsure where to start.

## Manager's Aid
The book's Manager's Aid repo has spreadsheets that pair well with this chapter:
- [9-Box-PerformanceAnalysis.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/9-Box-PerformanceAnalysis.xlsx): use it alongside your coaching and mentoring plans to think about performance and potential. Keep the data out of AI tools.
- [ManaagersAid-Template.xlsx](https://github.com/TransitioningSoftwareDevelopment/SoftwareDevelopmentManager/blob/main/ManaagersAid-Template.xlsx): the general manager's aid template, useful for tracking 1:1 follow-ups and action items.
