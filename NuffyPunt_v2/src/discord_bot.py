import requests
from .config import DISCORD_WEBHOOK

def build_embed(alert):
    # Build a Discord embed payload for better visuals
    embed = {
        "title": "Value Bet Alert",
        "description": f"**{alert.get('teams')[0]} vs {alert.get('teams')[1]}**",
        "color": 3066993,
        "fields": [
            {"name": "Sport", "value": alert.get("sport"), "inline": True},
            {"name": "Bookmaker", "value": alert.get("bookmaker"), "inline": True},
            {"name": "Pick", "value": f"{alert.get('pick')} @ {alert.get('odds')}", "inline": True},
            {"name": "Edge", "value": f"{alert.get('edge'):.2%}", "inline": True}
        ]
    }
    return embed

def send_to_discord(alert):
    if not DISCORD_WEBHOOK:
        print("[discord_bot] DISCORD_WEBHOOK not configured.")
        return
    payload = {
        "username": "Nuffy Punt",
        "embeds": [build_embed(alert)]
    }
    try:
        res = requests.post(DISCORD_WEBHOOK, json=payload, timeout=10)
        if res.status_code not in (200,204):
            print(f"[discord_bot] Discord response: {res.status_code} - {res.text}")
    except Exception as e:
        print(f"[discord_bot] Error sending alert: {e}")
