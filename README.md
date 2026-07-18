# LangChain Agent with Tools 🤖

A simple **Streamlit** app that demonstrates how to build a **tool-calling AI agent** with **LangChain** and **Google Gemini**. It's a learning project exploring how LangChain agents decide when to use custom tools vs. answering from their own knowledge.

## What it does

The agent is given two custom tools:

| Tool | Purpose |
|---|---|
| `calculator` | Evaluates math expressions (e.g. `"12 * (4 + 3)"`) |
| `word_counter` | Counts the number of words in a piece of text |

You ask a question through a Streamlit text box, and the agent (powered by Gemini `gemini-2.5-flash-lite`) decides whether it can answer directly or needs to call one of the tools — then returns the final response.

## Project structure

```
.
├── app.py             # Streamlit UI + agent setup (LLM, prompt, tools, executor)
├── tools.py            # Custom LangChain tools (calculator, word_counter)
├── main.py             # Placeholder entry point (not used by the app)
├── requirements.txt    # Python dependencies
└── .python-version     # Pinned Python version
```

## How it works

1. **`tools.py`** defines two functions decorated with LangChain's `@tool`, turning them into callable tools the agent can invoke.
2. **`app.py`**:
   - Loads your `GOOGLE_API_KEY` from a `.env` file.
   - Initializes a `ChatGoogleGenerativeAI` model (Gemini).
   - Builds a prompt telling the agent to use tools only when necessary (e.g. for calculations or word counts).
   - Creates a `tool_calling_agent` and wraps it in an `AgentExecutor`.
   - Renders a minimal Streamlit UI with an input box and "Ask Agent" button.

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/techakash32/LangChain-Agent-with-Tools.git
cd LangChain-Agent-with-Tools
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your Google API key

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_google_api_key_here
```

You can generate a key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the app

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`) and start asking questions — try:
- `"What is 45 * (12 - 7)?"` → triggers the `calculator` tool
- `"How many words are in: LangChain makes building agents easier"` → triggers the `word_counter` tool
- `"What is the capital of France?"` → answered directly, no tool needed

## Tech stack

- [LangChain](https://python.langchain.com/) — agent orchestration & tool calling
- [Google Gemini](https://ai.google.dev/) — LLM backend (`gemini-2.5-flash-lite`)
- [Streamlit](https://streamlit.io/) — web UI
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management

## Notes / learning goals

This repo is part of a LangChain learning exercise, focused on:
- Defining custom tools with the `@tool` decorator
- Using `create_tool_calling_agent` + `AgentExecutor`
- Writing a system prompt that steers an agent toward tool use only when needed
- Wrapping a LangChain agent in a simple Streamlit front end

## Possible next steps

- Add more tools (e.g. web search, unit conversion)
- Add conversation memory so the agent remembers previous turns
- Stream responses instead of waiting for the full output
- Add error handling around the `calculator` tool's use of `eval` (currently unsafe for untrusted input)

## License

No license specified yet — add one (e.g. MIT) if you plan to share or open-source this project.
