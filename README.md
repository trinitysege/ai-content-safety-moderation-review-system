# AI Content Safety and Moderation Review System


> **Portfolio directory:** [View the complete AI & Data Work Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) for all 12 demonstrations, role mapping and live app links.

[![CI](https://github.com/trinitysege/ai-content-safety-moderation-review-system/actions/workflows/tests.yml/badge.svg)](https://github.com/trinitysege/ai-content-safety-moderation-review-system/actions/workflows/tests.yml) [![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=trinitysege%2Fai-content-safety-moderation-review-system&branch=main&mainModule=app.py)


An interactive human-in-the-loop moderation simulation for **Content Safety Reviewers**. It screens a queue of fictional user-generated posts, surfaces possible policy concerns, and records a moderator's final decision with category, severity and rationale.

## Features
- Moderation queue with eight fictional examples.
- Transparent keyword-based screening rules for threats, harassment, hateful/degrading language, self-harm concerns and scams.
- Suggested category and severity for triage.
- Human decisions: allow, remove, escalate or needs context.
- Required rationale for every saved decision.
- Downloadable moderation audit CSV.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
python -m unittest discover -s tests -v
```

## Practical job simulation
Review each queued item. Compare the automated flag with the full context, choose a final action, assign a policy category and severity, and write a concise rationale. Pay particular attention to item M008: it quotes threatening language for educational purposes, illustrating why keyword detection must not make the final decision.

## Results
The export records the automated signal and the human moderator's decision separately. This makes disagreements auditable and creates a starting point for false-positive and missed-violation analysis when a larger adjudicated dataset is available.

## Safety, privacy and limitations
This is a training prototype, not a production moderation model or emergency-response service. Keyword rules are intentionally limited and may miss paraphrases, multilingual content, sarcasm and context. A keyword hit is not proof of a violation. Self-harm-related examples are fictional and should be handled with care; this tool does not provide crisis support. Use human review and the applicable platform policy.

## Screenshots
Capture the review interface and an audit export preview as `screenshots/moderation-review.png`, then embed it here.

## CI
GitHub Actions installs dependencies and runs unit tests on pushes and pull requests.


## Live public demo

**[Launch AI Content Safety and Moderation Review System](https://trinitysege-ai-content-safety-moderation-review-syst-app-gslcfm.streamlit.app/)**

This application is published on Streamlit Community Cloud. The deployment uses the `main` branch, `app.py` entry point and dependencies listed in `requirements.txt`. The GitHub source code, sample data, documentation and automated tests remain available in this repository.

Before sharing this demo with employers, test the sample workflow in a private browser window and confirm that uploads, review actions and downloads work as expected.
