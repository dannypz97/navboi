from pathlib import Path
from agent.planner import Planner

PROJECT_ROOT = Path(__file__).resolve().parents[3]

class ColorScenarioPlanner(Planner):
    """
    A scripted planner to test the color selection scenario:
    1. Navigate to home (if not already there)
    2. Click 'Playground' link
    3. Select 'Yellow' background
    4. Select 'Black' text
    5. Take a screenshot
    """
    def __init__(self, user_goal):
        super().__init__(user_goal)
        self.step = 0
    
    def plan_next(self, state, history):
        current_url = state.get("url", "")
        
        if "index" in current_url or current_url.endswith("/"):
             return {
                "type": "click",
                "selector": "#link-playground",
                "reasoning": "Moving to the playground to change colors."
            }
        
        if "playground" in current_url:
            history_lines = history.strip().split("\n") if history.strip() else []
            
            # Count how many 'select' actions we've done in playground
            select_count = sum(1 for line in history_lines if '"type": "select"' in line)
            
            if select_count == 0:
                return {
                    "type": "select",
                    "selector": "#bg-color",
                    "option": "yellow",
                    "reasoning": "Setting background color to yellow."
                }
            elif select_count == 1:
                return {
                    "type": "select",
                    "selector": "#text-color",
                    "option": "black",
                    "reasoning": "Setting text color to black."
                }
            else:
                return {
                    "type": "screenshot",
                    "path": "yellow_black_test.png",
                    "reasoning": "Scenario complete, taking screenshot."
                }

        return {
            "type": "goto",
            "url": f"file://{PROJECT_ROOT}/examples/lorem_color_playground/index.html",
            "reasoning": "(Re)Starting the exploration."
        }