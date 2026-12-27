# os: read environment variables
# dotenv: load .env into the process
# crewai: Agent, Task, Crew, LLM

from crewai import LLM, Agent, Crew, Task
from dotenv import load_dotenv


def run_lesson1():
    load_dotenv()

    # llm = LLM(model=os.getenv("MODEL"), temperature=0.5)
    llm = LLM(
        model="ollama/qwen3.5:2b",
        base_url="http://localhost:11434",
        reasoning_effort="none",
        max_tokens=400,
    )

    teacherAgent = Agent(
        role="ERPNext Teacher",
        goal="Explain {topic} to a junior developer in simple words",
        backstory="You have 10 years of ERPNext experience. And you always explain topics with real world relevant business examples. You have provided solutions to complex enterprise businesses. you hate technical jargon you tend to explain concepts that fits in ones mind at one instance.",
        llm=llm,
        verbose=True,
    )

    explainerTask = Task(
        description="Explain {topic}. Include one real business example.",
        expected_output="Answer in bullet points with real world example",
        agent=teacherAgent,
    )

    crew = Crew(agents=[teacherAgent], tasks=[explainerTask], verbose=True)

    result = crew.kickoff(inputs={"topic": "User Roles and Permissions in ERPNext"})

    print("\n===== FINAL =====")
    print(result.raw)

    return result


if __name__ == "__main__":
    run_lesson1()
