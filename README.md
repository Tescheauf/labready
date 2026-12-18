# LabReady

**Lab-prep answers and saved reminders.**

LabReady is a local Python chat assistant for lab preparation. Ask how to get ready for a lab, where the lab is, or what to bring; it answers from three small record files and refuses when a record is missing. It also proposes a reminder and saves it only after you confirm.

- **Walkthrough (GitHub Pages):** <https://tescheauf.github.io/labready/>
- **Source:** this repository, branch `main`
- **Portfolio:** <https://tescheauf.github.io/>
- **Stack:** Python 3.11+, the `openai` package, a local HTTP server and plain HTML/CSS/JS. No framework.

![LabReady chat page](assets/ui-home.png)

## What it does

- **Answers from records.** The browser posts a message to `POST /api/chat`. The model chooses a route (`room`, `checklist`, `prepare` or `answer`); Python reads the matching local file and passes it in. If a record is missing, the assistant says so instead of guessing.
- **Confirms before saving.** `Remind me to bring a charger` is shown back as a proposal and is written to `reminders.txt` only after `yes`. `show reminders` lists what is saved.
- **Keeps the key on the server.** `OPENAI_API_KEY` is read by the Python server from the environment. The server serves only `index.html`, `style.css`, `app.js` and `/api/chat`; the browser never receives the key, the record files or `reminders.txt` (`/reminders.txt` returns 404).

LabReady was created for the Week 10 course lab ("Build Your First AI Agent with Python", AI Allowed), where it was titled **Agent Lab Assistant**. It is renamed LabReady for this portfolio release.

## Run locally

```powershell
cd app
python -m pip install -r requirements.txt

$env:OPENAI_BASE_URL = "https://ailab.gbu.edu.cn/v1"
$env:OPENAI_API_KEY = "YOUR_API_KEY"
$env:OPENAI_MODEL = "deepseek-v4-flash"

python server.py
```

Open <http://127.0.0.1:8000>. To use another port, set `$env:PORT = "8001"` before starting. Keep the server window open; `Ctrl + C` stops it. Use your own AILab key and never commit it.

The terminal versions are in `app/`: `python_chatbot.py` (edited Step 4), `agent_v5.py`, `agent_v6.py` and `agent_v7.py`. The website reuses `agent_v7.py`.

## Repository layout

| Path | What it is |
| --- | --- |
| `index.html` | The GitHub Pages walkthrough for this project |
| `assets/` | Four screenshots from a local run on 2026-12-18 |
| `app/` | The Python app and web chat page |
| `README.md` | This file |
| `.gitignore` | Keeps local reminders, caches and keys out of Git |

## Test steps

1. **Reminder:** type `Remind me to bring a charger`, reply `no`, then `show reminders` (empty). Repeat and reply `yes`, then `show reminders` (one item). In `agent_v6.py` / `agent_v7.py` it survives a restart; in `agent_v5.py` it is in memory only.
2. **Lab question:** ask `How should I get ready for lab if I arrive at 14:55?`. The Week 10 test record shows the answer gives Room B204, a laptop and charger, and says the loan desk (14:50) is closed.
3. **Missing record:** temporarily rename `loan_desk_closes.txt`; the assistant replies `I can't verify the answer. Missing record(s): loan_desk_closes.txt`. Restore the file.
4. **Website:** start `server.py`, open the address, ask a question and confirm a reminder. `/reminders.txt` should return 404.

## Checks and limits

The Week 10 test record (in my private Week 10 report) covers: history on/off, the system role, reminder yes/no, restart persistence for Step 6, the missing-record refusal, and the website checks. The four screenshots here were captured from a local run on 2026-12-18 with a placeholder key in the environment; they cover the reminder flow, which does not call the model. The model-backed questions were **not** re-run for this release, so the walkthrough cites the Week 10 record for them.

Known limits: a local single-process server; conversation history is an in-memory Python list; no authentication; the route choice depends on the model; no automated test suite; reminders are stored as plain local text. The three lab records are course sample values. This GitHub Pages site is a walkthrough only — the Python app is not hosted.

## Credits, permission and privacy

- **Course origin:** Week 10 individual lab, *Building Agentic AI Products with Vibe Coding*. The instructor-provided Step 4 starter file (`agent_v4.py`) is **not** in this repository and is not redistributed. Steps 5–7, the server and the web page are my own edited course work; the Week 10 report is not included.
- **Third-party material:** the `openai` Python package (MIT) and the AILab OpenAI-compatible endpoint. No third-party images, fonts or scripts are included. The four screenshots are my own captures of the local app.
- **Permission:** this release publishes only my own edited work, with the course origin stated. I keep the Week 10 report and the instructor starter private.
- **Privacy:** no API keys, student ID, email or personal reminders are included. `app/reminders.txt` is ignored by Git.
- **AI-use disclosure:** the original app is Week 10 AI-Allowed course work. For this Week 12 portfolio release, the walkthrough page, this README and the screenshot capture were prepared with AI help (DeepSeek Harness) on 2026-12-18 and reviewed before publishing.
