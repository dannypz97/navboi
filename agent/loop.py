from .executor import Executor
from .planner import Planner
from .observer import Observer
from .memory import Memory

class AgentLoop:
    def __init__(self, executor: Executor, planner: Planner, observer: Observer, memory: Memory):
        self.executor = executor
        self.planner = planner
        self.observer = observer
        self.memory = memory

    def run(self, start_url, steps=10):
        self.executor.goto(start_url)
        
        for step in range(steps):
            state = self.observer.observe()
            self.memory.add(state)
            action = self.planner.plan_next(state, self.memory.summarize())
            self.execute(action)
            self.memory.add(action)
    
    def execute(self, action):
        if action["type"] == "goto":
            self.executor.goto(action["url"])
        elif action["type"] == "click":
            self.executor.click(action["selector"])
        elif action["type"] == "select":
            self.executor.select(action["selector"], action["option"])
        elif action["type"] == "check":
            self.executor.check(action["selector"])
        elif action["type"] == "uncheck":
            self.executor.uncheck(action["selector"])
        elif action["type"] == "type":
            self.executor.type(action["selector"], action["text"])
        elif action["type"] == "screenshot":
            self.executor.screenshot(action["path"])
        elif action["type"] == "close":
            self.executor.close()
        else:
            raise ValueError(f"Unknown action type: {action['type']}")