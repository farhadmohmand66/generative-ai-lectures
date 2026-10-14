"""Teaching utilities — DeepSeek API via .env file."""

import os
import math

import numexpr as ne
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

# Load API key from .env file in this directory
load_dotenv()

DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_DEFAULT_MODEL = "deepseek-chat"


def get_llm(model: str | None = None, temperature: float = 0.0) -> ChatOpenAI:
    """Return a ChatOpenAI pointing at DeepSeek."""
    return ChatOpenAI(
        model=model or DEEPSEEK_DEFAULT_MODEL,
        temperature=temperature,
        openai_api_key=os.environ["DEEPSEEK_API_KEY"],
        openai_api_base=DEEPSEEK_BASE_URL,
    )


# --- Display helpers ---

def short(text: str, max_len: int = 300) -> str:
    text = str(text)
    return text if len(text) <= max_len else text[:max_len] + " …"


def print_update(update: dict, limit: int = 500):
    for node, state in update.items():
        print(f"\n--- {node} ---")
        if isinstance(state, dict):
            for key, val in state.items():
                val_str = str(val)
                if len(val_str) > limit:
                    val_str = val_str[:limit] + " …"
                print(f"  {key}: {val_str}")
        else:
            print(f"  {short(str(state), limit)}")


def show_graph(graph):
    try:
        from IPython.display import display, Image
        display(Image(graph.get_graph().draw_mermaid_png()))
    except Exception:
        try:
            print(graph.get_graph().draw_ascii())
        except Exception:
            print("[Graph display unavailable]")


# --- Shared tools ---

@tool
def calculator(expression: str) -> str:
    """Calculates a single mathematical expression, incl. complex numbers.

    Always add * to operations, examples:
      73i -> 73*i
      7pi**2 -> 7*pi**2
    """
    math_constants = {"pi": math.pi, "i": 1j, "e": math.e}
    result = ne.evaluate(expression.strip(), local_dict=math_constants)
    return str(result)


def print_tree(node, indent=0):
    """Pretty-print a tree of TreeNode objects (used by ToT)."""
    label = f"[{node.node_id}] {node.step[:80]}"
    if node.final_response:
        label += "  ✔ final"
    print("  " * indent + label)
    for child in node.children:
        print_tree(child, indent + 1)


def make_research_tools():
    """Return search/arxiv/wikipedia tools (skips any that fail to load)."""
    tools = []
    try:
        from langchain_community.tools import DuckDuckGoSearchRun
        tools.append(DuckDuckGoSearchRun())
    except Exception:
        pass
    try:
        from langchain_community.utilities import ArxivAPIWrapper
        from langchain_core.tools import Tool
        tools.append(Tool(name="arxiv", description="Search arXiv papers.", func=ArxivAPIWrapper().run))
    except Exception:
        pass
    try:
        from langchain_community.utilities import WikipediaAPIWrapper
        from langchain_core.tools import Tool
        tools.append(Tool(name="wikipedia", description="Search Wikipedia.", func=WikipediaAPIWrapper().run))
    except Exception:
        pass
    return tools
