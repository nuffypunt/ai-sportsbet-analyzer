from .fetch_odds import fetch_odds
from .model import predict_probs
from .discord_bot import send_to_discord
from .gspread_logger import log_alert
from .config import EDGE_THRESHOLD

def implied_prob(odd):
    try:
        return 1.0 / float(odd)
    except Exception:
        return 0.0

def check_for_value():
    print("[analyze] Fetching odds...")
    events = fetch_odds()
    alerts = []
    for e in events:
        teams = e.get("teams", [])
        if len(teams) < 2:
            continue
        probs = predict_probs(teams)
        for book in e.get("bookmakers", []):
            for market in book.get("markets", []):
                if market.get("key") != "h2h":
                    continue
                for outcome in market.get("outcomes", []):
                    name = outcome.get("name")
                    try:
                        odd = float(outcome.get("price"))
                    except (TypeError, ValueError):
                        continue
                    implied = implied_prob(odd)
                    model_prob = probs.get("Home") if name == teams[0] else probs.get("Away", 0.5)
                    edge = model_prob - implied
                    if edge > EDGE_THRESHOLD:
                        alert = {
                            "sport": e.get("sport"),
                            "teams": teams,
                            "bookmaker": book.get("title"),
                            "pick": name,
                            "odds": odd,
                            "edge": edge
                        }
                        alerts.append(alert)
    if not alerts:
        print("[analyze] No value bets found right now.")
    for a in alerts:
        print(f"[analyze] Sending alert: {a}")
        send_to_discord(a)
        log_alert(a)

if __name__ == "__main__":
    check_for_value()
