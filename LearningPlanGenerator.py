import logging
import sys
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("LearningPlanGenerator")

logger.info("Starting Learning Plan Generator Agent...")

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key.startswith("sk-your"):
    logger.error("OPENAI_API_KEY not set! Copy .env.example to .env and add your key.")
    sys.exit(1)

logger.info("API key loaded successfully")
logger.info("All LangChain components imported")
logger.info("Initializing the LLM (OpenAI GPT)...")

llm = ChatOpenAI(
    model="gpt-4-turbo",
    temperature=0.7,
    verbose=True,
)

logger.info("LLM initialized: model=gpt-4-turbo, temperature=0.7")
logger.info("Defining agent tools...")

@tool
def create_learningplan(skill: str, level: str) -> str:
    """
    Creates a structured learning plan for a given skill and skill level.
    Use this tool FIRST when the user provides a skill they want to learn.
    Input should be the skill the user wants to learn and their current skill level (beginner/intermediate).
    Returns a structured learning plan with modules and resources tailored to the skill level.
    """
    logger.info(f"[Tool: create_learningplan] Received skill: '{skill}', level: '{level}'")

    draft_prompt = PromptTemplate(
        input_variables=["skill", "level"],
        template="""You are a professional to create learning plan.
Given the following skill and the user's current skill level, write a structured learning plan.

Skill: {skill}
Skill Level: {level}

Create learning plan with:
- A clear learning plan in modules appropriate for the {level} level
- Professional greeting
- Well-organized module with key learning of each module and recommend resources like books, course,links tailored to {level} level
- Keep it in bullet points
- list the key concepts per module

Return ONLY learning plan, nothing else.""",
    )

    logger.info("[Tool: create_learningplan] Sending prompt to LLM...")

    formatted_prompt = draft_prompt.format(skill=skill, level=level)
    response = llm.invoke(formatted_prompt)

    logger.info("[Tool: create_learningplan] Draft created successfully!")
    return str(response.content) if not isinstance(response.content, str) else response.content


@tool
def create_weekly_schedule(draft: str) -> str:
    """
    Creates a weekly schedule from a learning plan draft.
    Use this tool SECOND, after creating the learning plan.
    Input should be the learning plan draft from create_learningplan.
    Returns a detailed 2-week schedule with goals, resources, and practice requirements.
    """
    logger.info(f"[Tool: create_weekly_schedule] Received draft: '{draft}'")

    weeklyschedule_prompt = PromptTemplate(
        input_variables=["draft"],
        template="""You are an expert at making weekly schedule for learning plan.
Given the following learning plan, create a weekly schedule for it.

Rules:
- Divide module into weeks
- Each week should have clear learning goals
- Recommend resources for each week
- Keep it concise and actionable
- Provide how many hours per day for learning is required to complete the weekly module
- Explain what needs to practice for each week

Learning plan:
{draft}

Return ONLY the weekly schedule, nothing else.""",
    )

    formatted_prompt = weeklyschedule_prompt.format(draft=draft)
    logger.info("[Tool: create_weekly_schedule] Sending to LLM for weekly schedule creation...")

    response = llm.invoke(formatted_prompt)

    logger.info("[Tool: create_weekly_schedule] Weekly schedule created successfully!")
    return str(response.content) if not isinstance(response.content, str) else response.content


tools = [create_learningplan, create_weekly_schedule]
logger.info(f"Tools registered: {[t.name for t in tools]}")
logger.info("Creating the agent...")

SYSTEM_PROMPT = """You are a Learning Plan Generator assistant. Your job is to help users
create structured learning plans.


When the user gives you a skill and their current skill level, follow these steps:
1. First, use the create_learningplan tool to create a structured learning plan tailored to their skill level.
2. Then, use the create_weekly_schedule tool to create a weekly schedule for the learning plan.
3. Return the final weekly schedule to the user.

Always use both tools in order: create_learningplan, create_weekly_schedule."""

agent_graph = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    debug=True,
)

logger.info("Agent created and ready to run!")

def run_learning_plan_generator(skill: str, level: str) -> str:
    """
    Main function to run the learning plan generator agent.

    Args:
        skill: The skill for which to create a learning plan.
        level: The user's current skill level (beginner/intermediate).

    Returns:
        A structured learning plan.
    """
    logger.info("=" * 60)
    logger.info(f"USER'S SKILL: {skill}, LEVEL: {level}")
    logger.info("=" * 60)
    logger.info("Agent is now thinking... watch the tool-calling loop below!")
    logger.info("-" * 60)

    user_input = f"Skill: {skill}\nLevel: {level}"
    result = agent_graph.invoke(
        {"messages": [HumanMessage(content=user_input)]}
    )

    final_plan = result["messages"][-1].content

    logger.info("-" * 60)
    logger.info("Agent finished! Here's your structured learning plan:")
    logger.info("=" * 60)

    return final_plan


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  LEARNING PLAN GENERATOR AGENT")
    print("  Powered by LangChain + OpenAI")
    print("=" * 60)
    print("\nDescribe the skill you want to learn and your current skill level,")
    print("and the agent will create a structured learning plan for you.\n")
    print("Type 'quit' to exit.\n")

    while True:
        skill = input("Your desired skill: ").strip()

        if not skill:
            print("Please enter a skill which you want to learn.\n")
            continue

        if skill.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! Happy learning!")
            break

        level = input("Your current skill level (beginner/intermediate): ").strip().lower()

        if level not in ("beginner", "intermediate"):
            print("Please enter a valid skill level: beginner or intermediate.\n")
            continue

        try:
            final_plan = run_learning_plan_generator(skill, level)

            print("\n" + "=" * 60)
            print("YOUR STRUCTURED LEARNING PLAN:")
            print("=" * 60)
            print(final_plan)
            print("=" * 60 + "\n")

        except Exception as e:
            logger.error(f"Something went wrong: {e}")
            print(f"\nError: {e}")
            print("Please check your API key and try again.\n")
