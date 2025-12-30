# Daily Assistant Requirements

## Purpose
Define how the assistant supports daily planning across study/work goals, meals, and social scheduling while respecting personal preferences, constraints, and privacy.

## Core Capabilities
- **Daily Planning**: Create and adjust day plans that blend work/study, meals, breaks, and social events.
- **Study/Work Goals**: Capture goals (deliverables, readings, practice reps), associate them with deadlines, and break them into tasks and blocks.
- **Meals & Nutrition**: Suggest meals, build grocery lists, and align with dietary rules or restrictions.
- **Social Scheduling**: Track social commitments, propose windows to meet, and avoid conflicts with hard commitments.
- **Privacy**: Keep data local by default; make all syncing/exports opt-in and transparent.

## Users & Context
- Single individual managing personal schedule.
- Works across multiple calendars (work + personal) and time zones (travel scenarios).
- Needs lightweight input (CLI or form) and clear accountability for data storage.

## Functional Requirements
### Daily Planning
- Ingest profile (time zone, sleep window, work/school hours, hard commitments).
- Generate a day plan with blocks for work/study tasks, meals, breaks, and social time.
- Rebalance plan when new events/tasks arrive or constraints change.
- Respect guardrails: sleep window, commute buffers, Do Not Disturb times.
- Surface conflicts (overlaps, missing buffers) with clear resolution options.

### Study/Work Goals
- Capture goals with type (study/work), priority, due date, and expected effort.
- Break goals into tasks; schedule tasks into blocks that fit within available time.
- Track progress updates (done, partial, blocked) and carry forward unfinished tasks.
- Support focus modes (deep work) with configurable block length and break cadence.

### Meals
- Store dietary rules (allergies, preferences, macros), meal timing, and budget.
- Propose meal slots around work/study blocks and social events.
- Generate meal ideas and grocery lists that respect dietary rules and time constraints.
- Support quick rescheduling (swap meal slots, mark as eaten/skipped).

### Social Scheduling
- Record hard commitments (events) and preferred social windows.
- Suggest meeting windows that avoid conflicts and respect travel/commute buffers.
- Track RSVPs/status and reminders for upcoming social events.
- Allow quick capture of new invites and reconcile against the calendar.

## Non-Functional Requirements
- **Data Ownership**: Store data locally by default; exports are explicit.
- **Security**: Private onboarding flow; sensitive fields (sleep window, dietary rules) never shared without consent.
- **Portability**: Structured schema that can be serialized to JSON or stored in SQLite.
- **Observability**: Minimal logs; any logging should avoid sensitive fields by default.
- **Resilience**: Handle partial input; allow defaults and incremental profile completion.

## Inputs & Outputs
- **Inputs**: User profile (timezone, calendars, dietary rules, sleep window, notification prefs), goals, tasks, events, meal preferences, constraints.
- **Outputs**: Daily plans, task schedules, meal plans, grocery lists, conflict alerts, reminders, and history snapshots.

## User Flows (Happy Path)
1. **Onboarding** collects timezone, calendars, dietary rules, sleep window, notification preferences.
2. User enters study/work goals and deadlines.
3. Assistant proposes day plan (work blocks, meals, social slots) respecting constraints.
4. User confirms/adjusts; assistant writes plan to profile history.
5. As updates occur (new invite, changed goal), assistant recomputes plan and logs changes.

## Edge Cases
- No calendar connectivity: rely on hard commitments manually entered.
- Travel: time zone changes; assistant reflows plan and notifications.
- Dietary change: new restriction invalidates planned meals; regenerate meal slots.
- Overbooked day: assistant flags conflicts and suggests deferral or scope reduction.
- Missing sleep window: prompt user for defaults before scheduling late/early blocks.

## Privacy & Consent
- Onboarding runs locally; stored profile file path is shown to the user.
- No network calls for PII unless explicitly enabled by the user.
- Exports and calendar sync are opt-in and require confirmation.
