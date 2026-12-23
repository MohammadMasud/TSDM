# Independent review checklist (requirements and architecture)

<!-- Chapter 15 structural remedies: an independent review for conflicts of interest, an organization-level comparison of alternatives, and Conway's Law as a checkpoint.
     Use it in a design or requirements review. The reviewer should not be the author or the sponsor. -->

**Item reviewed:** **Author (role):** **Reviewer (role, independent):** **Date:**

## Requirements
- [ ] The need can be explained simply, even if the solution is complex.
- [ ] We checked whether a similar capability already exists in the organization. Systems checked: ___
- [ ] The requirement is documented in full scope, versioned and timestamped (not dripping in over time).
- [ ] No obvious conflict of interest (e.g., the requester gains control of a process).

## Architecture and design
- [ ] Each major technology choice traces to a functional or non-functional requirement with numbers (volume, latency, users, growth).
- [ ] At least two alternatives were compared, with pros and cons, including the simplest viable option.
- [ ] No "fad check" failures: BPM, rules engines, big-data platforms, NoSQL, ML or AI, blockchain are justified by real use cases.
- [ ] **Conway's Law checkpoint**: does the design mirror who we're comfortable with, rather than what's right? Which teams or systems did we *not* talk to?
- [ ] No vested-interest pressure (a vendor or tool pushed from above without evaluation), or it's disclosed and evaluated.
- [ ] Maintainability: someone other than the author can maintain this; documentation is part of the DoD.

## Outcome
☐ Approved ☐ Approved with conditions ☐ Needs rework
Conditions or questions:
