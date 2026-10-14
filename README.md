# Generative AI with LangChain

Practical notebooks on LLM agents and multi-agent systems using **DeepSeek API** (`deepseek-chat`).

## Directory

```
├── Lecture_1_Chapter_5_Intelligent_Agents.pdf        ← Lecture 1 slides
├── Lecture_2_Chapter_6_Multi_Agent_Systems.pdf        ← Lecture 2 slides
├── notebooks/
│   ├── 01_intelligent_agents.ipynb                  ← Lecture 1: agents & tools
│   ├── 02_multi_agent_systems.ipynb                 ← Lecture 2: multi-agent systems
│   ├── teaching_utils.py                            ← Shared utilities (LLM, tools, helpers)
│   └── .env                                         ← Your DeepSeek API key (create this)
├── requirements.txt
└── README.md
```

## Notebooks

| Notebook | Topic |
|----------|-------|
| `01_intelligent_agents.ipynb` | Tool calling, ReACT loop, defining tools, error handling, structured output, plan-and-solve agent |
| `02_multi_agent_systems.ipynb` | Semantic router, reflection, streaming, handoffs, human-in-the-loop, Tree of Thoughts, memory |

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file in `notebooks/` with your DeepSeek API key:

```
DEEPSEEK_API_KEY=sk-your-key-here
```

Then open the notebooks:

```bash
cd notebooks && jupyter lab
```

## Reference

- *Generative AI with LangChain*, 2nd ed., Ben Auffarth & Leonid Kuligin (Packt)
- Official repository: https://github.com/benman1/generative_ai_with_langchain (branch `second_edition`, MIT licence)
- LangChain docs: https://python.langchain.com
- LangGraph docs: https://langchain-ai.github.io/langgraph
- DeepSeek API: https://platform.deepseek.com
