from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process

# Load environment variables
load_dotenv()

# -----------------------------
# Worker Agent 1
# -----------------------------
market_researcher = Agent(
    role="Market Research Specialist",
    goal="Analyze the target market and identify customer needs.",
    backstory="""
    You are an experienced market researcher who studies
    customer behavior, competitors, and market trends.
    """,
    verbose=True,
    allow_delegation=False
)

# -----------------------------
# Worker Agent 2
# -----------------------------
content_planner = Agent(
    role="Content Strategy Specialist",
    goal="Create content ideas for product promotion.",
    backstory="""
    You specialize in creating engaging content strategies
    for marketing campaigns.
    """,
    verbose=True,
    allow_delegation=False
)

# -----------------------------
# Worker Agent 3
# -----------------------------
social_media_expert = Agent(
    role="Social Media Specialist",
    goal="Develop a social media promotion strategy.",
    backstory="""
    You are an expert in social media marketing and audience engagement.
    """,
    verbose=True,
    allow_delegation=False
)

# -----------------------------
# Manager Agent
# -----------------------------
manager = Agent(
    role="Marketing Strategy Manager",
    goal="Coordinate worker agents and produce a complete marketing strategy.",
    backstory="""
    You are a senior marketing manager responsible for planning,
    delegation, and combining outputs from specialized team members.
    """,
    verbose=True,
    allow_delegation=True
)

# -----------------------------
# Tasks
# -----------------------------

research_task = Task(
    description="""
    Research the target market for {product}.
    Identify customer needs, competitors, and trends.
    """,
    expected_output="Market research report.",
    agent=market_researcher
)

content_task = Task(
    description="""
    Based on the research findings,
    create content ideas for promoting {product}.
    """,
    expected_output="Content strategy plan.",
    agent=content_planner
)

social_task = Task(
    description="""
    Based on the research and content strategy,
    create a social media campaign plan.
    """,
    expected_output="Social media marketing strategy.",
    agent=social_media_expert
)

# -----------------------------
# Crew
# -----------------------------

crew = Crew(
    agents=[
        manager,
        market_researcher,
        content_planner,
        social_media_expert
    ],
    tasks=[
        research_task,
        content_task,
        social_task
    ],
    process=Process.hierarchical,
    manager_agent=manager,
    verbose=True
)

# -----------------------------
# Run
# -----------------------------

if __name__ == "__main__":

    result = crew.kickoff(
        inputs={
            "product": "AI-Powered Fitness App"
        }
    )

    print("\nFINAL MARKETING STRATEGY\n")
    print(result)