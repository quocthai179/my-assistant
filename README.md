# my-assistant

A simple web-based chatbot using Python (Flask) and Google Gemini API.

## Planning Toolkit

- **Requirements**: see `docs/requirements.md` for the end-to-end planning scope (daily planning, study/work goals, meals, and social scheduling).
- **Profile + History Schema**: see `docs/profile_history_schema.md` for a portable data model (JSON or SQLite) covering routines, preferences, constraints, and hard commitments.
- **Private Onboarding (CLI)**: run the onboarding flow locally to collect time zone, calendars, dietary rules, sleep window, and notification preferences.

### Run the onboarding flow

```
python onboarding.py --output data/profile.json
```

Flags:
- `--output`: destination for the generated profile JSON (default: `data/profile.json`).
- `--overwrite`: replace an existing profile without prompting.

## How to run

1. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
2. Export your Gemini API Key:
    ```
    export GEMINI_API_KEY=your_gemini_api_key
    ```
3. Run app:
    ```
    python app.py
    ```

4. Open your browser and visit: http://localhost:5000

---

## Note

- Get your Gemini API key at [https://ai.google.dev](https://ai.google.dev/)
