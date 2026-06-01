def calc_lay_stake_free_bet(back_odds: float, lay_odds: float, free_bet: float, commission: float = 0.05) -> dict:
    """Puntata lay ottimale per una free bet SNR (Stake Not Returned)."""
    lay_stake = free_bet * (back_odds - 1) / (lay_odds - commission)

    profit_back_wins = (back_odds - 1) * free_bet - lay_stake * (lay_odds - 1)
    profit_lay_wins = lay_stake * (1 - commission)
    avg_profit = (profit_back_wins + profit_lay_wins) / 2
    efficiency = avg_profit / free_bet * 100

    return {
        "lay_stake": round(lay_stake, 2),
        "profit_back_wins": round(profit_back_wins, 2),
        "profit_lay_wins": round(profit_lay_wins, 2),
        "avg_profit": round(avg_profit, 2),
        "efficiency": round(efficiency, 1),
    }


def calc_lay_stake_qualifying(back_odds: float, lay_odds: float, back_stake: float, commission: float = 0.05) -> dict:
    """Puntata lay ottimale per una qualifying bet (puntata reale per sbloccare bonus)."""
    lay_stake = back_stake * back_odds / (lay_odds - commission)

    profit_back_wins = (back_odds - 1) * back_stake - lay_stake * (lay_odds - 1)
    profit_lay_wins = lay_stake * (1 - commission) - back_stake
    qualifying_loss = (profit_back_wins + profit_lay_wins) / 2

    return {
        "lay_stake": round(lay_stake, 2),
        "profit_back_wins": round(profit_back_wins, 2),
        "profit_lay_wins": round(profit_lay_wins, 2),
        "qualifying_loss": round(qualifying_loss, 2),
    }


def bookmaker_margin(odds_list: list) -> float:
    """Margine (overround) del bookmaker dato un elenco di quote."""
    return round((sum(1 / o for o in odds_list) - 1) * 100, 2)


def implied_probability(odds: float) -> float:
    return round(1 / odds * 100, 2)
