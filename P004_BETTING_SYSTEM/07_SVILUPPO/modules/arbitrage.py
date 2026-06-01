def find_arbitrage(events: list, min_profit_pct: float = 0.5) -> list:
    """
    Cerca opportunità di arbitraggio confrontando le quote di più bookmaker.
    Per ogni partita prende la quota migliore per ogni esito da bookmaker diversi.
    """
    matches: dict = {}
    for ev in events:
        key = f"{ev['home_team']} vs {ev['away_team']}"
        if key not in matches:
            matches[key] = {
                "home": ev["home_team"],
                "away": ev["away_team"],
                "commence_time": ev.get("commence_time", ""),
                "bookmakers": [],
            }
        matches[key]["bookmakers"].append(ev)

    arbs = []
    for match_key, match_data in matches.items():
        bms = match_data["bookmakers"]
        if len(bms) < 2:
            continue

        best_home = max(bms, key=lambda x: x.get("home_odds", 0))
        best_draw = max(bms, key=lambda x: x.get("draw_odds", 0))
        best_away = max(bms, key=lambda x: x.get("away_odds", 0))

        h = best_home.get("home_odds", 0)
        d = best_draw.get("draw_odds", 0)
        a = best_away.get("away_odds", 0)

        if h <= 1 or d <= 1 or a <= 1:
            continue

        total_implied = 1 / h + 1 / d + 1 / a

        if total_implied < 1:
            profit_pct = (1 / total_implied - 1) * 100
            if profit_pct >= min_profit_pct:
                arbs.append({
                    "match": match_key,
                    "commence_time": match_data["commence_time"],
                    "profit_pct": round(profit_pct, 2),
                    "total_implied": round(total_implied, 4),
                    "home_odds": h,
                    "home_book": best_home.get("bookmaker"),
                    "draw_odds": d,
                    "draw_book": best_draw.get("bookmaker"),
                    "away_odds": a,
                    "away_book": best_away.get("bookmaker"),
                })

    return sorted(arbs, key=lambda x: x["profit_pct"], reverse=True)


def calc_arb_stakes(home_odds: float, draw_odds: float, away_odds: float, total_stake: float) -> dict:
    """Calcola la ripartizione ottimale dello stake per garantire lo stesso ritorno su tutti gli esiti."""
    total_implied = 1 / home_odds + 1 / draw_odds + 1 / away_odds

    if total_implied >= 1:
        return {"error": f"Nessun arbitraggio: somma probabilità implicite = {total_implied:.4f} (deve essere < 1)"}

    profit_pct = (1 / total_implied - 1) * 100
    guaranteed_return = total_stake / total_implied

    stake_home = guaranteed_return / home_odds
    stake_draw = guaranteed_return / draw_odds
    stake_away = guaranteed_return / away_odds

    return {
        "stake_home": round(stake_home, 2),
        "stake_draw": round(stake_draw, 2),
        "stake_away": round(stake_away, 2),
        "total_stake": round(total_stake, 2),
        "guaranteed_return": round(guaranteed_return, 2),
        "guaranteed_profit": round(guaranteed_return - total_stake, 2),
        "profit_pct": round(profit_pct, 2),
    }
