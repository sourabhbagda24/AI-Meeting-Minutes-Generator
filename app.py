import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

from agents import build_agents, run_agent


load_dotenv()

st.set_page_config(
    page_title="AI MOM Generator",
    page_icon="📝"
)

st.title("AI Meeting Minutes Generator")
st.write("Paste your Google Meet transcript and generate a professional MOM.")


transcript = st.text_area(
    "Meeting Transcript",
    height=300,
    placeholder="Paste your meeting transcript here..."
)


if st.button("Generate MOM"):

    if not transcript.strip():
        st.warning("Please paste a transcript first.")
        st.stop()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        st.error("GROQ_API_KEY not found. Add it in your .env file.")
        st.stop()


    with st.spinner("AI agents are analyzing the meeting..."):

        agents = build_agents(
            api_key,
            "llama-3.3-70b-versatile",
            0.2
        )

        results = {
            name: run_agent(agents, name, transcript)
            for name in [
                "summary",
                "decision",
                "action_item",
                "deadline",
                "outcome"
            ]
        }


        mom = f"""
# Minutes of Meeting (MOM)

## Meeting Summary
{results["summary"].summary}


## Discussion Points
{"".join(f"- {x}\n" for x in results["summary"].discussion_points)}


## Decisions Taken
{"".join(f"- {x}\n" for x in results["decision"].decisions)}


## Action Items

| Owner | Task | Priority | Status |
|---|---|---|---|
{"".join(
    f"| {x.owner} | {x.task} | {x.priority} | {x.status} |\n"
    for x in results["action_item"].action_items
)}


## Deadlines
{"".join(
    f"- {x.task} → {x.owner} → {x.deadline}\n"
    for x in results["deadline"].deadlines
)}


## Outcomes
{"".join(
    f"- {x}\n"
    for x in results["outcome"].outcomes
)}


## Next Steps
{"".join(
    f"- {x}\n"
    for x in results["outcome"].next_steps
)}
"""


    st.success("MOM Generated Successfully!")

    st.subheader("Generated Minutes of Meeting")

    st.markdown(mom)


    st.download_button(
        label="Download MOM",
        data=mom,
        file_name=f"MOM_{datetime.now():%Y%m%d_%H%M%S}.md",
        mime="text/markdown"
    )