from .classify import classify
from .models import Task
from .planner import make_plan
from .router import route


def prepare(objective: str) -> dict[str, object]:
    task: Task = classify(objective)
    return {"task": task, "plan": make_plan(task), "route": route(task)}
