"""Gate + supervisor core (importable, stdlib only)."""
from datetime import datetime, timezone
CHECKS=[("fit","Fit"),("facts_verified","Facts"),("route_live","Route"),
("document_ready","Document"),("numbers_recorded","Numbers"),
("wording_exact","Wording"),("cost_free","Cost"),("visible","Visibility")]
def check_item(item, tracker_text=""):
    failures=[f"{label}: check failed" for field,label in CHECKS if not item.get(field)]
    key=(item.get("duplicate_key") or "").strip()
    if not key: failures.append("duplicate check: no exact duplicate_key given")
    elif tracker_text and key.lower() in tracker_text.lower():
        failures.append(f"duplicate check: '{key}' already exists in tracker")
    return failures
def parse_time(v): return datetime.fromisoformat(v.replace("Z","+00:00"))
def check_lanes(data, idle_minutes=60, now=None):
    now=now or datetime.now(timezone.utc); problems=[]
    for lane in data.get("lanes",[]):
        name=lane.get("name","?"); last=lane.get("last_completed")
        if last:
            idle=(now-parse_time(last)).total_seconds()/60
            if idle>idle_minutes: problems.append(f"{name}: idle {int(idle)} minutes, new assignment needed")
        else: problems.append(f"{name}: no last completed work recorded")
        if not lane.get("next_assignment"): problems.append(f"{name}: next assignment not written")
        for b in lane.get("blocked",[]): problems.append(f"{name}: blocked parked: {b}")
        for p in lane.get("pending_decisions",[]): problems.append(f"{name}: DECISION NEEDED: {p}")
    return problems
