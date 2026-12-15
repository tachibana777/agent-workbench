from .models import Plan, Task


def make_plan(task: Task) -> Plan:
    phases = ["inspect", "implement", "verify", "document"]
    if task.complexity == "high":
        phases.insert(1, "research")
    risks = ["requirements may be incomplete", "provider capabilities must be verified"]
    if task.domain == "cybersecurity":
        risks.append("security activity requires explicit authorization and scope")
    return Plan(task.objective, phases, ["all requested outputs exist", "automated checks pass", "limitations are recorded"], risks)
