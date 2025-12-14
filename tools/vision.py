import google.generativeai as genai
from dotenv import load_dotenv
import os
from PIL import Image

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_screen(image_path: str) -> str:
    img = Image.open(image_path)

    prompt = """
    You are a mobile QA vision agent.
    Describe:
    1. What screen this is
    2. What apps or buttons are visible
    3. What actions a user can take next
    """

    response = model.generate_content([prompt, img])
    return response.text

if __name__ == "__main__":
    latest = sorted(os.listdir("screenshots"))[-1]
    path = os.path.join("screenshots", latest)
    print(analyze_screen(path))
