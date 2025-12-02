import requests
from .config import ODDS_API_KEY, SPORTS, BASE_ODDS_URL

def fetch_odds():
    all_events = []
    headers = {"Accept": "application/json"}
    for sport in SPORTS:
        url = f"{BASE_ODDS_URL}/{sport}/odds"
        params = {
            "apiKey": ODDS_API_KEY,
            "regions": "au,us,uk",
            "markets": "h2h",
            "oddsFormat": "decimal"
        }
        try:
            res = requests.get(url, params=params, headers=headers, timeout=15)
            res.raise_for_status()
            events = res.json()
            for e in events:
                all_events.append({
                    "sport": sport,
                    "id": e.get("id"),
                    "commence_time": e.get("commence_time"),
                    "teams": e.get("teams", []),
                    "bookmakers": e.get("bookmakers", [])
                })
        except Exception as ex:
            print(f"[fetch_odds] Error fetching {sport}: {ex}")
    return all_events
