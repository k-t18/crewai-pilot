from crewai import LLM, Agent, Crew, Process, Task
from dotenv import load_dotenv


def run_lesson2():
    load_dotenv()
    # llm = LLM(model=os.getenv("MODEL"), temperature=0.3)
    llm = LLM(
        model="ollama/qwen3.5:2b",
        base_url="http://localhost:11434",
        reasoning_effort="none",
        max_tokens=400,
    )

    researcher = Agent(
        role="ERPNext Researcher",
        goal="Find the key facts about {topic}",
        backstory="You are precise. You only state facts, no opinions, no fluff.",
        llm=llm,
        verbose=True,
    )

    writer = Agent(
        role="LinkedIn Writer",
        goal="Turn research into a short, engaging LinkedIn post",
        backstory="You write for Indian developers. Simple English, no buzzwords.",
        llm=llm,
        verbose=True,
    )

    research_task = Task(
        description="Research {topic}. Cover: what it is, when to use it, one common mistake.",
        expected_output="5 factual bullet points. under 100 words.",
        agent=researcher,
    )

    write_task = Task(
        description="Write a LinkedIn post using the research. Max 120 words.",
        expected_output="A LinkedIn post with a hook line, under 120 words, and 3 hashtags.",
        agent=writer,
        context=[research_task],
        output_file="output/post.md",
    )

    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, write_task],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff(inputs={"topic": "Workflows in ERPNext"})

    for task_output in result.tasks_output:
        print(f"\n----- {task_output.agent} -----")
        print(task_output.raw)

    return result


if __name__ == "__main__":
    run_lesson2()
