import os
from dotenv import load_dotenv

load_dotenv()

ODDS_API_KEY = os.getenv("ODDS_API_KEY")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")
EDGE_THRESHOLD = float(os.getenv("EDGE_THRESHOLD", 0.03))
ENABLE_GSHEET = os.getenv("ENABLE_GSHEET", "False").lower() in ("1", "true", "yes")
GSPREAD_CREDS_file = os.getenv("GSPREAD_CREDS_FILE", "")

SPORTS = [
    "basketball_nba",
    "americanfootball_nfl",
    "aussierules_afl",
    "soccer_epl",
    "rugby_league_nrl",
    "mma_mixed_martial_arts",
    "tennis_atp",
    "icehockey_nhl",
    "baseball_mlb"
]

BASE_ODDS_URL = "https://api.the-odds-api.com/v4/sports"
LOG_CSV = "data/alerts_log.csv"
