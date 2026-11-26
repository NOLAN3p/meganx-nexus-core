"""Nexus Core: deterministic, bounded demonstration. No OS tools or model calls."""
from dataclasses import dataclass, asdict
from typing import Literal
import hashlib
import json

Tier = Literal["hot", "warm", "cold"]

@dataclass(frozen=True)
class Record:
    key: str
    text: str
    tier: Tier

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def run_demo():
    # Fictional support ticket, intentionally incomplete first plan.
    ticket = {"id": "DEMO-001", "summary": "Customer reports an unavailable dashboard",
              "classification": "support", "contains_personal_data": False}
    plan = {"action": "draft_response", "requires_review": False,
            "evidence": [], "external_action": False}
    events = [{"stage": "PLAN", "status": "done", "detail": "Prepared a fictional support response."}]
    issues = []
    if not plan["requires_review"]:
        issues.append("Human review missing")
    if not plan["evidence"]:
        issues.append("Evidence missing")
    events.append({"stage": "CRITIC", "status": "repair", "detail": "; ".join(issues)})
    repaired = {**plan, "requires_review": True, "evidence": ["DEMO-001: simulated ticket"]}
    events.append({"stage": "REPAIR", "status": "done", "detail": "Added review gate and fixture evidence."})
    valid = repaired["requires_review"] and bool(repaired["evidence"]) and not repaired["external_action"]
    events.append({"stage": "VALIDATE", "status": "pass" if valid else "fail",
                   "detail": "No external action; evidence and review present."})
    records = [Record("current", "Demo ticket awaiting human review", "hot"),
               Record("summary", "Critic found missing evidence and approval", "warm"),
               Record("history", "Nexus historical design reference: December 2025", "cold")]
    result = {"schema": "nexus.demo.v1", "mode": "deterministic_fixture", "ticket": ticket,
              "events": events, "memory": [asdict(r) for r in records],
              "validated": bool(valid), "external_actions": 0, "review_required": True}
    result["digest"] = digest(result)
    return result

if __name__ == "__main__":
    print(json.dumps(run_demo(), indent=2, ensure_ascii=False))
