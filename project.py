import os
from typing import TypedDict


class pipelinestate(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str


from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)


def editor_node(state: pipelinestate) -> dict:

    prompt = f"""
    You are an expert copy editor.

    Your task is to improve the following text while preserving the original meaning.

    Instructions:
    - Correct grammar, spelling, and punctuation.
    - Improve sentence structure and readability.
    - Remove unnecessary repetition.
    - Make the writing clear, concise, and natural.
    - Maintain the original tone and intent.
    - Do not add new information or change the meaning.
    - Return only the edited text.
    - Do not include explanations, notes, markdown, or quotation marks.

    Text:
    {state["raw_input"]}
    """
    response = llm.invoke(prompt)

    return {"edited_text": response.content.strip()}

def scriptwriter_node(state: pipelinestate) -> dict:
    """Stage 2: Converts edited text into an engaging YouTube script."""

    print("\n--- [Stage 2] Executing Scriptwriter Node ---")

    prompt = f"""
    You are a charismatic YouTube content creator.

    Transform the edited text into a highly engaging YouTube video script.

    Instructions:
    - Start with a powerful hook that grabs attention in the first few seconds.
    - Keep the tone conversational and natural.
    - Write as if you are speaking directly to the viewer.
    - Use simple, easy-to-understand language.
    - Add smooth transitions between ideas.
    - Make the script energetic and engaging.
    - Preserve all important information from the original text.
    - Do not use stage directions like [Camera], [Scene], or [Music].
    - Do not include titles or headings.
    - Return only the final script.

    Edited Text:
    {state["edited_text"]}
    """

    response = llm.invoke(prompt)

    return {
        "script_text": response.content.strip()
    }

def translator_node(state: pipelinestate) -> dict:
    """Stage 3: Translates the script into natural flowing Hinglish."""

    print("\n--- [Stage 3] Executing Hinglish Translator Node ---")

    prompt = f"""
    You are an expert content localizer for the Indian audience.

    Your task is to convert the following YouTube script into natural,
    conversational Hinglish.

    Instructions:
    - Preserve the original meaning.
    - Do NOT translate word-for-word.
    - Mix Hindi and English naturally.
    - Use simple everyday language.
    - Make it sound like a real Indian YouTuber.
    - Keep the tone energetic and engaging.
    - Do not repeat information.
    - Do not shorten or add new content.
    - Return only the final Hinglish script.

    Script:
    {state["script_text"]}
    """

    response = llm.invoke(prompt)

    return {
        "final_output": response.content.strip()
    }

#  now state and node are ready now its time to create graph now we have to connect these nodes and for that you have to use the edges

from langgraph.graph import StateGraph, START, END

graph = StateGraph(pipelinestate)
#  add the nodes in graph
graph.add_node("editor",editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",translator_node)

# add edges (sequential - one after another)

graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)

# compile the graph

app = graph.compile()
result = app.invoke({
    "raw_input": "AI agents are the future of technology. They can think, plan, and act on their own. LangGraph helps build reliable AI workflows."
})


# output
print("your result are : - \n\n")
print(result['final_output'])