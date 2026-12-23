# Technical Debt to Pay note

<!-- Chapter 10, "Refactoring: When to refactor?". The book suggests every first release ships with a release note AND a "Technical Debt to Pay" note: an IOU from the developers that triggers refactoring until end of life. Keep it alongside the release note. -->

**System / release:**
**Date:**
**Expected remaining life of this code:** <!-- if it is truly near end of life, don't invest; but code often lives a decade past its predicted EOL -->

## Debts incurred
| ID | Shortcut or debt | Why we took it | Cost per release if unpaid | Trigger to pay | Owner (role) | Target sprint / release |
|---|---|---|---|---|---|---|
| TD-1 | | <!-- e.g., deadline, unknown requirement --> | <!-- extra test time, slower changes, incident risk --> | <!-- e.g., before next feature in this area --> | | |
| TD-2 | | | | | | |
| TD-3 | | | | | | |

## Fear map
<!-- The book's air-raid siren: where is the team scared to touch the code? -->
-

## Safety net before refactoring
- Current test coverage of the affected areas: <!-- unit / functional -->
- Tests to add first:

## Bad smells noticed
<!-- From Fowler's Refactoring: duplicate code, large class, long parameter list, data class… -->
-

## Architectural refactoring needed?
<!-- Has the usage, purpose or ecosystem changed so much that code-level refactoring isn't enough? -->

## Review cadence
<!-- E.g., reviewed at every sprint planning; at least X% of capacity reserved for paying debt. -->
