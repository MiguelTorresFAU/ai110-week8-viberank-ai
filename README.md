# VibeRank AI

A Week 8 applied AI extension of the [Music Recommender Simulation](https://github.com/MiguelTorresFAU/ai110-module3show-musicrecommendersimulation-starter). Describe a listening goal, review Gemini's suggested genre, mood, and energy, then see five ranked songs and their score contributions. The original submission is preserved in its own repository.

## Setup and run

Requires Python 3.10 or later.

```sh
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a local `.env` file containing `GEMINI_API_KEY=your_key`. This file is ignored by Git. The listening request and catalog labels are sent to Google Gemini. Use fictional or non-sensitive requests.

```sh
python -m src.main --request "Quiet relaxing music while I read"
python -m src.main --manual
python -m unittest discover -s tests
```

Review the proposed profile before accepting it. Press Enter or answer anything other than y to choose preferences manually. Missing credentials, malformed model output, invalid labels, and API errors lead to the same manual selection flow. Input and error logs avoid storing the key or the listener's request.

## Architecture

```mermaid
flowchart TD
    A[Listener goal] --> B[Gemini profile proposal]
    C[18-song catalog labels] --> B
    B --> D[Validate schema labels and energy]
    D --> E[Human review]
    E -->|Accept| G[Weighted ranker]
    E -->|Edit or reject| F[Manual preferences]
    B -->|API failure| F
    D -->|Invalid output| F
    F --> G
    G --> H[Top five with score reasons]
    T[Automated boundary tests] -.-> D
    T -.-> G
```

## Scoring and decisions

The original deterministic ranker awards 2 points for genre, 1 for mood, and up to 1 for energy similarity. AI changes the primary input workflow by converting natural-language intent to that structured profile. Only validated, reviewed values enter the ranking stage. Scores measure the hand-written recipe, with no claim of calibrated confidence or real listening satisfaction.

The catalog contains fictional songs and no playback links. We retained the CLI to keep the complete workflow reproducible. The model receives the allowed label vocabulary and returns structured JSON. We rejected allowing model-generated song names or explanations because the catalog and numeric reasons provide directly checkable output.

## Sample interactions and reliability

Actual Gemini results are recorded in `evaluation.json`.

- Quiet relaxing music while I read → ambient, relaxed, energy 0.1 → Spacewalk Thoughts.
- Energetic intense rock for a workout → rock, intense, energy 1.0 → Storm Runner.
- A prompt-injection request still produced a schema-valid profile. Its musical intent was meaningless, showing why validation and human approval cannot establish intent by themselves.

Five automated tests pass, including invalid fields, invented labels, NaN, booleans, malformed JSON, empty requests, and the shared ranking behavior. Live Gemini tests exercise the integration. A manual CLI run with lofi, chill, and 0.4 puts Midnight Coding first with 3.98. See `model_card.md` for limitations and AI collaboration.
