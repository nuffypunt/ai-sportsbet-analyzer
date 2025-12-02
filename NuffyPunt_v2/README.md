# Nuffy Punt v2 — Upgraded AI SportsBet Analyzer

Features added in v2:
- Discord embed alerts (rich message cards)
- Scheduled scanning every 5 minutes (run_loop)
- Proper logging to CSV (built-in)
- Optional Google Sheets logging (disabled by default)
- Placeholder model training pipeline (scikit-learn)
- Multi-sport support: NBA, NFL, AFL, EPL, NRL, UFC, Tennis, NHL, MLB
- Render deployment via render.yaml (auto-deploy + env vars)

## Quick start (macOS)
1. Create virtualenv and activate:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` → `.env` and fill:
   - ODDS_API_KEY
   - DISCORD_WEBHOOK
   - EDGE_THRESHOLD (optional)
   - ENABLE_GSHEET=False (optional)
   - GSPREAD_CREDS_FILE (if enabling gsheet)
4. Run once:
   ```bash
   python -m src.analyze
   ```
5. Run the scheduler (local):
   ```bash
   python -m src.run_loop
   ```

## Deploy to Render
1. Push this repo to GitHub.
2. On Render, create a new Web Service connected to the repo.
3. Add environment variables in Render's dashboard.
4. Deploy — Render will run the `startCommand` in render.yaml which starts the run loop.

## Notes
- Google Sheets logging is optional and disabled by default. See `src/gspread_logger.py` for setup steps.
- Replace the placeholder ML model in `src/model.py` with a trained model for production.
- Respect The Odds API rate limits.
