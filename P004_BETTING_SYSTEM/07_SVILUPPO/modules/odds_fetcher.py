import requests
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.the-odds-api.com/v4"

SOCCER_LEAGUES = {
    "Serie A": "soccer_italy_serie_a",
    "Champions League": "soccer_uefa_champs_league",
    "Europa League": "soccer_uefa_europa_league",
    "Premier League": "soccer_epl",
    "La Liga": "soccer_spain_la_liga",
    "Bundesliga": "soccer_germany_bundesliga",
    "Ligue 1": "soccer_france_ligue_one",
    "Serie B": "soccer_italy_serie_b",
}


def get_api_key() -> str:
    return os.getenv("ODDS_API_KEY", "")


def fetch_odds(sport_key: str, regions: str = "eu", markets: str = "h2h") -> dict:
    api_key = get_api_key()
    if not api_key:
        return {"error": "API key mancante — crea il file .env con ODDS_API_KEY"}

    url = f"{BASE_URL}/sports/{sport_key}/odds/"
    params = {
        "apiKey": api_key,
        "regions": regions,
        "markets": markets,
        "oddsFormat": "decimal",
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return {
            "data": resp.json(),
            "remaining": resp.headers.get("x-requests-remaining", "?"),
            "used": resp.headers.get("x-requests-used", "?"),
        }
    except requests.HTTPError as e:
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except requests.RequestException as e:
        return {"error": str(e)}


def parse_events(raw_data: list) -> list:
    """Trasforma la risposta API in lista di eventi con le migliori quote per bookmaker."""
    events = []
    for ev in raw_data:
        for bm in ev.get("bookmakers", []):
            for market in bm.get("markets", []):
                if market["key"] != "h2h":
                    continue
                outcomes = {o["name"]: o["price"] for o in market["outcomes"]}
                events.append({
                    "home_team": ev["home_team"],
                    "away_team": ev["away_team"],
                    "commence_time": ev.get("commence_time", ""),
                    "bookmaker": bm["title"],
                    "home_odds": outcomes.get(ev["home_team"], 0),
                    "draw_odds": outcomes.get("Draw", 0),
                    "away_odds": outcomes.get(ev["away_team"], 0),
                })
    return events
