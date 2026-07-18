from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from schemas import *

RULES = """
You are an expert meeting assistant.
Read the full transcript.
Ignore filler words and repetition.
If information is missing, return 'Not Mentioned' or 'Not Specified'.
Never guess.
"""

AGENTS = {
    "summary": (
        SummaryOutput,
        "Generate a meeting summary and key discussion points.",
    ),
    "decision": (
        DecisionOutput,
        "Extract all decisions made.",
    ),
    "action_item": (
        ActionItemOutput,
        "Extract action items with owner, task, priority and status.",
    ),
    "deadline": (
        DeadlineOutput,
        "Extract deadlines with task and owner.",
    ),
    "outcome": (
        OutcomeOutput,
        "Extract outcomes, next steps and risks.",
    ),
}


def create_agent(llm, schema, task):
    prompt = ChatPromptTemplate.from_messages([
        ("system", f"{RULES}\nTask: {task}"),
        ("user", "{transcript}"),
    ])
    return prompt | llm.with_structured_output(schema)


def build_agents(api_key, model, temperature=0.2):
    llm = ChatGroq(
        groq_api_key=api_key,
        model=model,
        temperature=temperature,
    )

    return {
        name: create_agent(llm, schema, task)
        for name, (schema, task) in AGENTS.items()
    }


def run_agent(agents, name, transcript):
    return agents[name].invoke({"transcript": transcript})