from .models import Task

_DOMAINS = {
    "cybersecurity": ("security", "vulnerability", "cve", "penetration", "threat"),
    "documentation": ("document", "manual", "guide", "pdf", "docx", "writing"),
    "presentation": ("slide", "presentation", "powerpoint", "pptx", "diagram"),
    "engineering": ("code", "software", "bug", "test", "api", "repository", "build"),
}


def classify(objective: str) -> Task:
    text = objective.lower()
    domain = "engineering"
    for candidate, words in _DOMAINS.items():
        if any(word in text for word in words):
            domain = candidate
            break
    complexity = "high" if len(text.split()) > 30 or any(w in text for w in ("architecture", "migrate", "ecosystem")) else "medium"
    capabilities = ["planning", "verification"]
    if "test" in text or "bug" in text:
        capabilities.append("debugging")
    if "security" in text or "vulnerability" in text:
        capabilities.append("scope-guard")
    return Task(objective, domain, complexity, capabilities)
