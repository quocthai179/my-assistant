# Profile + History Schema

A portable schema that can be serialized to JSON or mapped to SQLite tables. It separates **profile** (long-lived preferences/constraints) from **history** (plans, logs, and changes over time).

## JSON Shape (Default Local Storage)
```jsonc
{
  "version": "1.0.0",
  "profile": {
    "user": {
      "name": "Optional display name",
      "timezone": "America/Chicago",
      "calendars": [
        { "label": "work", "source": "local", "address": "" },
        { "label": "personal", "source": "local", "address": "" }
      ]
    },
    "sleep": { "start": "22:30", "end": "06:30" },
    "work_study": {
      "default_hours": [
        { "days": ["mon", "tue", "wed", "thu", "fri"], "start": "09:00", "end": "17:30" }
      ],
      "focus_block": { "length_minutes": 90, "break_minutes": 15 }
    },
    "meals": {
      "dietary_rules": ["vegetarian", "nut_free"],
      "meal_times": ["08:00", "12:30", "19:00"],
      "budget_per_meal": 15
    },
    "notifications": {
      "channels": ["email", "push"],
      "quiet_hours": { "start": "21:30", "end": "07:30" }
    },
    "constraints": {
      "commute_buffer_minutes": 20,
      "social_windows": [
        { "days": ["fri", "sat"], "start": "18:30", "end": "22:30" }
      ],
      "avoid_locations": []
    },
    "hard_commitments": [
      {
        "id": "event-001",
        "title": "Team sync",
        "start": "2024-11-07T15:00:00-06:00",
        "end": "2024-11-07T15:30:00-06:00",
        "location": "Zoom",
        "type": "work"
      }
    ]
  },
  "history": {
    "entries": [
      {
        "date": "2024-11-07",
        "plan": {
          "blocks": [
            { "type": "focus", "goal_id": "goal-123", "start": "09:00", "end": "10:30" },
            { "type": "meal", "label": "lunch", "start": "12:30", "end": "13:00" },
            { "type": "social", "title": "Friend dinner", "start": "19:00", "end": "20:30" }
          ]
        },
        "changes": [
          { "timestamp": "2024-11-07T11:45:00-06:00", "action": "swap", "details": "Moved focus block later" }
        ],
        "progress": {
          "tasks_completed": ["task-789"],
          "notes": "Felt low energy after lunch; prefer earlier deep work."
        }
      }
    ],
    "goals": [
      {
        "id": "goal-123",
        "title": "Complete research summary",
        "type": "work",
        "priority": "high",
        "due": "2024-11-10",
        "expected_effort_hours": 5,
        "tasks": [
          { "id": "task-1", "title": "Literature review", "status": "done" },
          { "id": "task-2", "title": "Outline", "status": "in_progress" }
        ]
      }
    ]
  }
}
```

## SQLite Mapping (Optional)
- **profiles**: id (PK), version, user_name, timezone, notification_json, constraints_json
- **calendars**: id (PK), profile_id (FK), label, source, address
- **sleep_windows**: id (PK), profile_id (FK), start_time, end_time
- **work_study_hours**: id (PK), profile_id (FK), days_mask, start_time, end_time
- **focus_blocks**: id (PK), profile_id (FK), length_minutes, break_minutes
- **meal_rules**: id (PK), profile_id (FK), dietary_rules_json, meal_times_json, budget_per_meal
- **hard_commitments**: id (PK), profile_id (FK), title, start, end, location, type
- **history_entries**: id (PK), profile_id (FK), date
- **history_blocks**: id (PK), entry_id (FK), type, label, goal_id, start, end, metadata_json
- **history_changes**: id (PK), entry_id (FK), timestamp, action, details
- **goals**: id (PK), profile_id (FK), title, type, priority, due, expected_effort_hours
- **tasks**: id (PK), goal_id (FK), title, status

## Rationale
- **Profile vs. History**: Separates long-lived preferences from day-to-day activity, enabling reset/replay of plans.
- **Typed Blocks**: History uses typed blocks (focus, meal, social, break) to keep scheduling logic simple.
- **JSON Columns**: SQLite mapping uses JSON columns for flexible preferences (notifications, constraints) without complex joins.
- **IDs Everywhere**: Stable ids allow syncing with external calendars or future APIs.
- **Time Formats**: Use ISO-8601 for timestamps and HH:MM for daily times to simplify parsing.
