import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()

class Planner:
    def __init__(self, user_goal):
        self.system_prompt = ""
        self.model_name = ""
        self.user_goal = user_goal
    
    def plan_next(self, state, history):
        raise NotImplementedError

class GeminiPlanner(Planner):
    def __init__(self, user_goal):
        super().__init__(user_goal)
        self.system_prompt = """
            You are an autonomous browser agent.

            Explore the web app according to the user's instructions, taking the most reasonable action at each step.

            You can perform actions:
            - goto(url)
            - click(selector)
            - type(selector, text)
            - check(selector)
            - uncheck(selector)
            - select(selector, option)
            - screenshot(path)

            Return next action in JSON:
            {
              "action": "...",
              "selector": "...",
              "option": "...",
              "text": "...",
              "path": "...",
              "reasoning": "..."
            }
            Leave out the irrelevant fields. For instance, if action is "goto", leave out "selector", "option", "text", and "path".
        """.strip()
        self.model_name = "gemini-2.5-flash"

    def plan_next(self, state, history):
        prompt = f"""
        User Goal:
        {self.user_goal}

        Current State:
        {state}

        History:
        {history}

        What should I do next?
        """.strip()

        response = client.models.generate_content(
            model=self.model_name,
            config=types.GenerateContentConfig(
                system_instruction=self.system_prompt,
                response_mime_type="application/json"
            ),
            contents=prompt
        )
        
        return json.loads(response.text)