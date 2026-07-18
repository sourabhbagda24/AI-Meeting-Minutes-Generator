# AI Meeting Minutes Generator 📝

A **Streamlit** app that turns a raw meeting transcript (e.g. from Google Meet, Zoom, or Teams) into a clean, professional **Minutes of Meeting (MOM)** document — automatically, using AI agents powered by **Groq's LLaMA 3.3 70B** model.

## What it does

Paste a meeting transcript into the app, click **"Generate MOM"**, and 5 specialized AI agents analyze it in parallel to extract:

| Agent | Extracts |
|---|---|
| `summary` | Meeting summary + key discussion points |
| `decision` | Decisions made during the meeting |
| `action_item` | Tasks with owner, priority, and status |
| `deadline` | Tasks with their owner and deadline |
| `outcome` | Outcomes, next steps, and risks |

Each agent returns **structured output** (via Pydantic schemas) instead of free-form text, so the final MOM is always consistently formatted. The result is displayed as a Markdown report in the app and can be downloaded as a `.md` file.

## Project structure

```
.
├── app.py             # Streamlit UI + button logic that assembles the final MOM
├── agents.py           # Builds the 5 AI agents and runs them against the transcript
├── schemas.py          # Pydantic models defining each agent's structured output
├── main.py             # Placeholder entry point (not used by the app)
├── requirements.txt    # Python dependencies
└── .python-version     # Pinned Python version
```

## How it works

1. **`schemas.py`** defines Pydantic models (`SummaryOutput`, `DecisionOutput`, `ActionItemOutput`, `DeadlineOutput`, `OutcomeOutput`) describing the exact shape of data each agent must return.
2. **`agents.py`** builds one LangChain agent per task using `ChatGroq` + `with_structured_output`, so each agent's response is forced into its schema. A shared system prompt (`RULES`) tells every agent to ignore filler words, never guess, and return "Not Mentioned" when info is missing.
3. **`app.py`**:
   - Loads your `GROQ_API_KEY` from a `.env` file.
   - Takes the transcript from a text box.
   - Runs all 5 agents against it.
   - Assembles their outputs into one formatted Markdown MOM (Summary, Discussion Points, Decisions, Action Items table, Deadlines, Outcomes, Next Steps).
   - Displays it in-app and offers a **Download MOM** button.

## Setup

### 1. Get the project
Download/clone the project folder and open it in VS Code.

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get a free key from [Groq Console](https://console.groq.com/keys).

### 5. Run the app
```bash
streamlit run app.py
```
Then open the local URL Streamlit prints (usually `http://localhost:8501`), paste a meeting transcript, and click **Generate MOM**.

## Tech stack

- [LangChain](https://python.langchain.com/) — agent orchestration & structured output
- [Groq](https://groq.com/) — fast LLM inference (`llama-3.3-70b-versatile`)
- [Streamlit](https://streamlit.io/) — web UI
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management
- [Pydantic](https://docs.pydantic.dev/) — structured output validation

## Example

Paste a transcript like:
```
Rahul: Let's start the sprint review. Priya, what's the status on the login module?
Priya: Login module and payment gateway are done. Notification system needs 2 more days.
Rahul: Okay, deadline for notification system is Friday. Amit, you own that.
```

Click **Generate MOM** and get back a structured report with summary, decisions, an action items table (owner/task/priority/status), deadlines, and next steps — ready to share with your team.

## Possible next steps

- Add support for uploading transcript files (`.txt`, `.docx`) instead of pasting text
- Add speaker-based analysis (who spoke the most, sentiment per speaker)
- Export MOM as PDF/Word in addition to Markdown
- Add error handling for malformed/very long transcripts
- Add conversation memory if used for recurring meeting series

## License

No license specified yet — add one (e.g. MIT) if you plan to share or open-source this project.
