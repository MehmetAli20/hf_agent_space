# Hugging Face Agents Course: Unit 1, run locally for free

My work for Unit 1 of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course). Everything runs on my laptop with a local model served by [Ollama](https://ollama.com), so there are no API costs.

I passed the Unit 1 quiz and earned the course's **Fundamentals certificate** (December 2026).

## What is here

| File | What it does |
|---|---|
| `hf_agent_tryout.ipynb` | An agent built by hand, with no framework: a system prompt in the Thought / Action / Observation format, a stop sequence, JSON parsing, a Python tool call, and a second model call with the result. The course uses a hosted model here; I pointed the same `InferenceClient` at Ollama's OpenAI-compatible endpoint. |
| `first_agent.py` | A `smolagents` `CodeAgent` with three tools (local time in a timezone, sum of two integers, DuckDuckGo search) and a Gradio chat UI. |
| `test_ollama.py` | Smoke test: can smolagents reach the local model? |

## Setup

Model: `qwen3.5:9b` with an 8,192-token context. On my RTX 3070 Laptop GPU (8 GB) it takes about 6.4 GB, and Ollama keeps about 12% of it on the CPU.

1. Install Ollama and pull the model. On Windows, the Ollama app already serves the API at `http://127.0.0.1:11434`.
   ```
   ollama pull qwen3.5:9b
   ```
2. Install [uv](https://docs.astral.sh/uv/) and the dependencies (Python 3.14):
   ```
   uv sync
   ```
3. Run:
   ```
   uv run test_ollama.py
   uv run first_agent.py
   ```
   For the notebook, pick the `.venv` interpreter as the kernel.

## What I learned

- **Why the stop sequence matters.** Without `stop=["Observation:"]`, the model wrote the Observation itself and made up the weather ("rainy, around 12°C"). With the stop sequence, my code ran the tool, and the model answered with the tool's output ("sunny"). The model is autoregressive: it keeps adding tokens until something stops it.
- **The agent trusts its tools.** I made `calculate_sum` return a value 12 too low on purpose. Asked "30 plus 20", the agent answered 38 without checking. Tool output enters the context as fact, so tools need their own tests. Prompt injection uses the same path.
- **Tool docstrings are parsed.** smolagents builds each tool's schema from the type hints and the `Args:` section. One trailing space after `Args:` raised `DocstringParsingException`.
- **Gradio share links.** In smolagents, `GradioUI.launch()` defaults to `share=True`. Gradio then downloads an FRP tunnel client, which Windows Defender flagged as `PUA:Win32/FRProxy`. A public link would also let anyone make the agent run Python on my machine, so I launch with `share=False`.