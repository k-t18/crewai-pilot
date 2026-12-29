from datetime import datetime
from zoneinfo import ZoneInfo
from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool

llm = LLM(
    model="ollama/qwen3.5:2b",
    base_url="http://localhost:11434",
    reasoning_effort="none",
    max_tokens=400,
)


def run_native_llm():

    response = llm.call("whats the time in kolkata right now?")
    print(response)


def run_crewai_llm():

    @tool("Get Current Time")
    def get_current_time(timezone: str) -> str:
        """Returns the current date and time for an IANA timezone like 'Asia/Kolkata' or 'America/New_York'."""
        now = datetime.now(ZoneInfo(timezone))
        return now.strftime(f"%A, %d %B %Y, %I:%M %p ({timezone})")

    assistant = Agent(
        role="Assistant",
        goal="Answer questions accurately",
        backstory="You never guess facts like time or date. You always use your tools for them.",
        tools=[get_current_time],
        llm=llm,
        verbose=True,
    )

    task = Task(
        description="What's the time in Tokyo right now? and whats the time in delhi right now? and what how many hrs difference are there between them?",
        expected_output="The exact current time in one sentence.",
        agent=assistant,
    )

    print(Crew(agents=[assistant], tasks=[task], verbose=True).kickoff().raw)


if __name__ == "__main__":
    # run_native_llm()
    run_crewai_llm()
