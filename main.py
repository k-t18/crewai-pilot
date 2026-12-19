import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

load_dotenv()

# 1. Dimaag
llm = LLM(model=os.getenv("MODEL"), temperature=0.3)

# 2. Employee
teacher = Agent(
    role="ERPNext Teacher",
    goal="Explain {topic} to a junior developer in simple words",
    backstory="You have 10 years of ERPNext experience and you hate jargon.",
    llm=llm,
    verbose=True,        # agent ka sochna terminal mein dikhega
)

# 3. Kaam
explain = Task(
    description="Explain {topic}. Include one real business example.",
    expected_output="Exactly 3 bullet points, then 1 example in 2 lines.",
    agent=teacher,
)

# 4. Team
crew = Crew(agents=[teacher], tasks=[explain], verbose=True)

result = crew.kickoff(inputs={"topic": "Workflow in ERPNext"})

print("\n===== FINAL =====")
print(result.raw)