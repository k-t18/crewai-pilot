# Learning Changelog

A running log of what I learn while working through CrewAI. Newest entries go first.

## 2026-12-29: Tools

- Learned what tools are and how they work, then built one.
- Asked a local Qwen model (`qwen3.5:2b`) for the current time in Kolkata. It confidently gave a wrong answer (evidence below).
- Built a `Get Current Time` tool so the agent can look up the correct time instead of guessing.

**Evidence: Qwen without a tool**

Prompt: `whats the time in kolkata right now?`

> As of now, it is **3:42 PM (15:42)** on a Saturday in Kolkata, India. This is because Kolkata observes **India Standard Time (IST)**, which is UTC+5:30, while the previous day in many parts of Europe was 6:48 PM EST (UTC+5).
>
> *(Note: If you are checking this for a specific task later today or tomorrow when the daylight saving time rules apply in India, please let me know!)*

| | Qwen's answer | Actual |
|---|---|---|
| Time | 3:42 PM | 4:49 PM IST |
| Day | Saturday | Tuesday |
| Daylight saving in India | Implied that it applies | Not observed |

This output is from a re-run on 2026-12-29, sent directly to Ollama. The wording and the wrong time can change on each run.

Code: [lessons/lesson3.py](lessons/lesson3.py) | Notes: [understanding/tools.md](understanding/tools.md)

## 2026-12-27: Local models with Ollama

- Tested the lessons with a local model, then switched them from cloud models to `qwen3.5:2b` running on Ollama.
- Capped each response with `max_tokens` to keep local runs short.
- Cleaned up imports to satisfy Ruff's import-sorting rule (I001).

Code: [lessons/lesson1.py](lessons/lesson1.py), [lessons/lesson2.py](lessons/lesson2.py)

## 2026-12-20: Multi-agent crews and project structure

- Built a sequential crew with two agents: a researcher that gathers facts about an ERPNext topic, and a writer that turns them into a LinkedIn post.
- Passed one task's output to the next using `context`, and saved the final post using `output_file`.
- Moved Lesson 1 into its own module, so it can be imported or run with `python -m lessons.lesson1`. `main.py` is now just the entry point.

Code: [lessons/lesson2.py](lessons/lesson2.py), [main.py](main.py)

## 2026-12-19: First CrewAI agent

- Set up a Python 3.13 virtual environment with `uv`, because CrewAI did not support Python 3.14.
- Built a first agent and task: an ERPNext teacher that explains a topic in simple words.
- Loaded the model name and API keys from a git-ignored `.env` file.
- Ran into free-tier 429 and 503 errors from Gemini and OpenRouter, and noted the idea of trying several models until one works. The committed code uses a single model.

Code: [lessons/lesson1.py](lessons/lesson1.py)
