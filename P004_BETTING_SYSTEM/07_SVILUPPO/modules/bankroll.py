import pandas as pd
import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "bets_log.csv")

COLUMNS = ["date", "match", "bet_type", "bookmaker", "odds", "stake", "result", "profit", "bankroll", "notes"]


def kelly_stake(bankroll: float, odds: float, true_prob: float, fraction: float = 0.5) -> dict:
    """
    Calcola la puntata ottimale con il Kelly Criterion.
    fraction: Kelly frazionale (0.25, 0.5, 0.75, 1.0) — riduce la volatilità.
    """
    b = odds - 1
    p = true_prob
    q = 1 - p

    kelly_full = (b * p - q) / b

    if kelly_full <= 0:
        return {
            "kelly_fraction": 0,
            "actual_fraction": 0,
            "stake": 0,
            "expected_value_pct": round((b * p - q) * 100, 2),
            "edge": round((true_prob * odds - 1) * 100, 2),
            "note": "EV negativo: questa scommessa non ha valore matematico.",
        }

    actual_fraction = kelly_full * fraction
    stake = bankroll * actual_fraction
    edge = true_prob * odds - 1

    return {
        "kelly_fraction": round(kelly_full * 100, 2),
        "actual_fraction": round(actual_fraction * 100, 2),
        "stake": round(stake, 2),
        "expected_value_pct": round(edge * 100, 2),
        "edge": round(edge * 100, 2),
    }


def load_log() -> pd.DataFrame:
    if os.path.exists(LOG_FILE):
        try:
            return pd.read_csv(LOG_FILE)
        except Exception:
            pass
    return pd.DataFrame(columns=COLUMNS)


def save_bet(
    match: str,
    bet_type: str,
    bookmaker: str,
    odds: float,
    stake: float,
    result: str,
    profit: float,
    bankroll: float,
    notes: str = "",
) -> None:
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    df = load_log()
    new_row = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "match": match,
        "bet_type": bet_type,
        "bookmaker": bookmaker,
        "odds": odds,
        "stake": stake,
        "result": result,
        "profit": profit,
        "bankroll": bankroll,
        "notes": notes,
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(LOG_FILE, index=False)


def delete_bet(index: int) -> None:
    df = load_log()
    if index in df.index:
        df = df.drop(index=index).reset_index(drop=True)
        df.to_csv(LOG_FILE, index=False)


def get_stats(df: pd.DataFrame) -> dict:
    if df.empty:
        return {}

    settled = df[df["result"].isin(["win", "loss"])]
    total_bets = len(settled)
    wins = len(settled[settled["result"] == "win"])
    losses = len(settled[settled["result"] == "loss"])
    total_profit = settled["profit"].sum()
    total_staked = settled["stake"].sum()
    roi = (total_profit / total_staked * 100) if total_staked > 0 else 0
    win_rate = (wins / total_bets * 100) if total_bets > 0 else 0

    by_type = settled.groupby("bet_type")["profit"].sum().to_dict()

    return {
        "total_bets": total_bets,
        "pending": len(df[df["result"] == "pending"]),
        "wins": wins,
        "losses": losses,
        "total_profit": round(total_profit, 2),
        "total_staked": round(total_staked, 2),
        "roi": round(roi, 2),
        "win_rate": round(win_rate, 2),
        "current_bankroll": df["bankroll"].iloc[-1] if not df.empty else 0,
        "profit_by_type": {k: round(v, 2) for k, v in by_type.items()},
    }
