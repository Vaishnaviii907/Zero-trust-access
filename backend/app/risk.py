from datetime import datetime

# simple in-memory placeholders
TRUSTED_IPS = set()
KNOWN_DEVICES_BY_USER = {}

def calc_risk(ip: str, device: str, login_dt: datetime, user_id: int | None) -> float:
    risk = 0.1
    if ip and ip not in TRUSTED_IPS:
        risk += 0.3
    if user_id is not None:
        known = KNOWN_DEVICES_BY_USER.get(user_id, set())
        if device and device not in known:
            risk += 0.3
    hour = login_dt.hour
    if hour < 6 or hour > 22:
        risk += 0.2
    return min(max(risk, 0.0), 1.0)

def map_decision(score: float) -> str:
    if score < 0.3:
        return "ALLOW"
    if score < 0.7:
        return "MFA"
    return "BLOCK"
