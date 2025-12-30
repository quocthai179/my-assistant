"""Private CLI onboarding to collect profile and history defaults for the assistant.

The script runs locally, writes a JSON profile, and avoids any network access. It
collects timezone, calendars, dietary rules, sleep window, and notification
preferences, then seeds an empty history structure for future planning.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


def prompt_text(message: str, default: Optional[str] = None, allow_empty: bool = False) -> str:
    suffix = f" [default: {default}]" if default else ""
    while True:
        value = input(f"{message}{suffix}: ").strip()
        if value:
            return value
        if value == "" and allow_empty:
            return ""
        if default is not None:
            return default
        print("Please enter a value or provide a default.")


def prompt_list(message: str) -> List[str]:
    raw = input(f"{message} (comma-separated, leave blank for none): ").strip()
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def prompt_time(message: str, default: Optional[str] = None, allow_empty: bool = False) -> Optional[str]:
    while True:
        suffix = f" [default: {default}]" if default else ""
        raw = input(f"{message} (HH:MM){suffix}: ").strip()
        if not raw and default:
            return default
        if not raw and allow_empty:
            return None
        try:
            datetime.strptime(raw, "%H:%M")
            return raw
        except ValueError:
            print("Please enter time in HH:MM (24h) format or leave blank if allowed.")


def prompt_calendars() -> List[Dict[str, str]]:
    calendars: List[Dict[str, str]] = []
    print("\nEnter calendars (leave label blank to finish):")
    while True:
        label = prompt_text("Calendar label", allow_empty=True)
        if not label:
            break
        source = prompt_text("Source (local/google/ics)", default="local")
        address = prompt_text("Address or ICS URL (optional)", default="", allow_empty=True)
        calendars.append({"label": label, "source": source, "address": address})
    if not calendars:
        calendars.append({"label": "default", "source": "local", "address": ""})
    return calendars


def build_profile() -> Dict[str, object]:
    print("\n--- Daily Assistant Onboarding ---\nThis flow stores data locally; paths are shown before saving.\n")
    name = prompt_text("Name (display only)", default="", allow_empty=True)
    timezone = prompt_text("Primary time zone (IANA, e.g., America/Chicago)")
    calendars = prompt_calendars()
    dietary_rules = prompt_list("Dietary rules or restrictions")
    sleep_start = prompt_time("Sleep start", default="22:30")
    sleep_end = prompt_time("Sleep end", default="06:30")
    quiet_start = prompt_time("Quiet hours start", allow_empty=True)
    quiet_end = prompt_time("Quiet hours end", allow_empty=True)
    notification_channels = prompt_list("Notification channels (email/push/sms)")

    profile = {
        "version": "1.0.0",
        "profile": {
            "user": {
                "name": name,
                "timezone": timezone,
                "calendars": calendars,
            },
            "sleep": {"start": sleep_start, "end": sleep_end},
            "meals": {"dietary_rules": dietary_rules, "meal_times": []},
            "notifications": {
                "channels": notification_channels,
                "quiet_hours": {
                    "start": quiet_start,
                    "end": quiet_end,
                },
            },
            "constraints": {
                "commute_buffer_minutes": 0,
                "social_windows": [],
            },
            "hard_commitments": [],
        },
        "history": {"entries": [], "goals": []},
    }
    return profile


def main() -> None:
    parser = argparse.ArgumentParser(description="Private onboarding to collect scheduling preferences.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/profile.json"),
        help="Where to store the generated profile JSON.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite an existing profile file without prompting.",
    )
    args = parser.parse_args()

    output_path: Path = args.output
    if output_path.exists() and not args.overwrite:
        print(f"Profile already exists at {output_path}. Use --overwrite to replace it.")
        return

    profile = build_profile()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(profile, indent=2))
    print(f"\nProfile saved locally to: {output_path}\nKeep this file private if it contains sensitive details.")


if __name__ == "__main__":
    main()
