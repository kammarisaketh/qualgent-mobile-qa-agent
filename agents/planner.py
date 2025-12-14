import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")

def plan_next_action(screen_description: str, goal: str) -> str:
    prompt = f"""
You are a mobile QA planner agent.

SCREEN:
{screen_description}

GOAL:
{goal}

Return the NEXT SINGLE ACTION the user should take.
Use simple language like:
- Tap YouTube icon
- Swipe up to open app drawer
- Tap search bar
"""

    response = model.generate_content(prompt)
    return response.text.strip()

if __name__ == "__main__":
    screen = "Android home screen with Gmail, Chrome, YouTube icons"
    goal = "Open YouTube"
    print(plan_next_action(screen, goal))
