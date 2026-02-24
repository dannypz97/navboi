import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.append(str(PROJECT_ROOT))

from agent.executor import PlaywrightExecutor

from agent.observer import Observer
from agent.memory import Memory
from agent.loop import AgentLoop
from tests.planners.lorem_color_playground.planner import ColorScenarioPlanner

executor = PlaywrightExecutor()
observer = Observer(executor)
planner = ColorScenarioPlanner("Display and screenshot black text on a yellow background")
memory = Memory()
loop = AgentLoop(executor, planner, observer, memory)

start_url = f"file://{PROJECT_ROOT}/examples/lorem_color_playground/index.html"
loop.run(start_url, steps=10)