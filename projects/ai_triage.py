import json
import os
import threading
import urllib.request
from .models import AdminNotification
from .notifications import send_push_notification

ARK_AI_URL = os.getenv("ARK_AI_URL", "https://ark.innovationark.co/v1/chat")
ARK_API_KEY = os.getenv("ARK_API_KEY", "")


def _call_ark_triage(prompt_text: str) -> dict | None:
    payload = {
        "model": "ark-ai",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are Ark, InnovationArk's internal lead triage assistant. "
                    "Analyze the incoming client inquiry and respond with VALID JSON ONLY "
                    "containing keys: summary (1 sentence), service_needed (Web platform | Mobile app | Future roadmap), "
                    "feasibility (High | Medium | Needs Scoping), next_step (short actionable recommendation)."
                ),
            },
            {"role": "user", "content": prompt_text},
        ],
        "temperature": 0.2,
        "max_tokens": 250,
    }
    headers = {"Content-Type": "application/json"}
    if ARK_API_KEY:
        headers["X-API-Key"] = ARK_API_KEY

    req = urllib.request.Request(
        ARK_AI_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    reply = data.get("reply", "").strip()
    start = reply.find("{")
    end = reply.rfind("}")
    if start != -1 and end != -1:
        return json.loads(reply[start : end + 1])
    return None


def _triage_worker(kind: str, ref_id: int, name: str, email: str, details: str):
    try:
        prompt = f"Type: {kind}\nClient: {name} ({email})\nDetails:\n{details}"
        result = _call_ark_triage(prompt)
        if not result:
            return
        summary = result.get("summary", "")
        service = result.get("service_needed", "Web/Mobile")
        feasibility = result.get("feasibility", "Needs Scoping")
        next_step = result.get("next_step", "Review in admin panel.")

        title = f"🤖 Ark AI Triage ({feasibility}): {name}"
        body = f"[{service}] {summary} — Next: {next_step}"

        AdminNotification.objects.create(
            title=title[:255],
            body=body,
            category=kind,
            reference_id=ref_id,
        )
        send_push_notification(
            title=title[:255],
            body=body,
            data={
                "type": f"{kind}_ai_triage",
                "id": ref_id,
                "feasibility": feasibility,
                "service_needed": service,
            },
        )
    except Exception:
        # Never interrupt or roll back stored lead data if AI endpoint is unreachable
        pass


def trigger_ai_triage_async(kind: str, ref_id: int, name: str, email: str, details: str):
    t = threading.Thread(
        target=_triage_worker,
        args=(kind, ref_id, name, email, details),
        daemon=True,
    )
    t.start()
