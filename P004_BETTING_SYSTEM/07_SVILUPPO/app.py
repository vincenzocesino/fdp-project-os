import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from dotenv import load_dotenv

load_dotenv()

from modules.matched_betting import (
    calc_lay_stake_free_bet,
    calc_lay_stake_qualifying,
    bookmaker_margin,
    implied_probability,
)
from modules.arbitrage import find_arbitrage, calc_arb_stakes
from modules.bankroll import kelly_stake, load_log, save_bet, delete_bet, get_stats
from modules.odds_fetcher import fetch_odds, parse_events, SOCCER_LEAGUES

st.set_page_config(
    page_title="Betting System",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Stile custom ──────────────────────────────────────────────
st.markdown("""
<style>
[data-testid="metric-container"] { background: #1e1e2e; border-radius: 8px; padding: 12px; }
.stTabs [data-baseweb="tab"] { font-size: 15px; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────
st.sidebar.title("⚽ Betting System")
api_key_set = bool(os.getenv("ODDS_API_KEY", "").strip())

page = st.sidebar.radio(
    "Sezione",
    ["Dashboard", "Matched Betting", "Sure Bet Finder", "Kelly Calculator", "Bet Log"],
)

if not api_key_set:
    st.sidebar.warning("Nessuna API key. Copia `.env.example` in `.env` e inserisci la chiave.")

st.sidebar.markdown("---")
st.sidebar.caption("Dati da [The Odds API](https://the-odds-api.com) · Piano gratuito: 500 req/mese")


# ═══════════════════════════════════════════════════════════════
# DASHBOARD
# ═══════════════════════════════════════════════════════════════
if page == "Dashboard":
    st.title("Dashboard")

    df = load_log()
    stats = get_stats(df)

    if not stats:
        st.info("Nessuna scommessa registrata. Aggiungi le prime bet nella sezione **Bet Log**.")
        st.stop()

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Bankroll", f"€{stats['current_bankroll']:.2f}")
    col2.metric("Profitto totale", f"€{stats['total_profit']:.2f}")
    col3.metric("ROI", f"{stats['roi']:.1f}%")
    col4.metric("Win rate", f"{stats['win_rate']:.1f}%")
    col5.metric("Scommesse", f"{stats['total_bets']} ({stats['pending']} pending)")

    if not df.empty:
        df_plot = df[df["result"].isin(["win", "loss"])].copy()
        if not df_plot.empty:
            df_plot["date"] = pd.to_datetime(df_plot["date"])
            df_plot = df_plot.sort_values("date")

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df_plot["date"],
                y=df_plot["bankroll"],
                mode="lines+markers",
                name="Bankroll",
                line=dict(color="#00cc88", width=2),
                fill="tozeroy",
                fillcolor="rgba(0,204,136,0.08)",
            ))
            fig.update_layout(
                title="Andamento Bankroll",
                xaxis_title="Data",
                yaxis_title="€",
                template="plotly_dark",
                height=320,
            )
            st.plotly_chart(fig, use_container_width=True)

        col_a, col_b = st.columns(2)
        with col_a:
            by_type = stats.get("profit_by_type", {})
            if by_type:
                fig2 = px.bar(
                    x=list(by_type.keys()),
                    y=list(by_type.values()),
                    title="Profitto per tipo di bet",
                    labels={"x": "Tipo", "y": "€"},
                    template="plotly_dark",
                    color=list(by_type.values()),
                    color_continuous_scale="RdYlGn",
                )
                st.plotly_chart(fig2, use_container_width=True)

        with col_b:
            settled = df[df["result"].isin(["win", "loss"])]
            if not settled.empty:
                result_counts = settled["result"].value_counts()
                fig3 = px.pie(
                    names=result_counts.index,
                    values=result_counts.values,
                    title="Distribuzione risultati",
                    template="plotly_dark",
                    color_discrete_map={"win": "#00cc88", "loss": "#ff4b4b"},
                )
                st.plotly_chart(fig3, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# MATCHED BETTING
# ═══════════════════════════════════════════════════════════════
elif page == "Matched Betting":
    st.title("Matched Betting Calculator")
    st.caption(
        "Copri la puntata back con una lay all'exchange per azzerare il rischio e incassare bonus/free bet."
    )

    tab1, tab2, tab3 = st.tabs(["Free Bet (SNR)", "Qualifying Bet", "Guida Bonus Italia"])

    # ── Free Bet ────────────────────────────────────────────────
    with tab1:
        st.subheader("Free Bet — Stake Not Returned")
        st.markdown("Il bookmaker ti dà una free bet: se vinci, tieni solo la vincita (non lo stake). Copri il rischio con una lay.")

        col1, col2 = st.columns(2)
        with col1:
            fb_amount = st.number_input("Importo Free Bet (€)", value=20.0, min_value=1.0, step=1.0)
            fb_back_odds = st.number_input("Quota Back (bookmaker)", value=3.00, min_value=1.01, step=0.05)
            fb_lay_odds = st.number_input("Quota Lay (exchange, es. Betfair)", value=3.10, min_value=1.01, step=0.05)
            fb_comm = st.slider("Commissione exchange (%)", 0.0, 10.0, 5.0, 0.5) / 100

        with col2:
            r = calc_lay_stake_free_bet(fb_back_odds, fb_lay_odds, fb_amount, fb_comm)
            st.metric("Puntata Lay da fare", f"€{r['lay_stake']}")
            st.metric("Profitto se vince BACK", f"€{r['profit_back_wins']}")
            st.metric("Profitto se vince LAY", f"€{r['profit_lay_wins']}")
            delta_color = "normal" if r["avg_profit"] >= 0 else "inverse"
            st.metric(
                "Profitto medio garantito",
                f"€{r['avg_profit']}",
                delta=f"Efficienza: {r['efficiency']}%",
                delta_color=delta_color,
            )

        if fb_lay_odds > fb_back_odds:
            st.warning("La quota lay è più alta della back: lo spread è ampio, l'efficienza cala. Cerca una quota lay più vicina alla back.")

    # ── Qualifying Bet ───────────────────────────────────────────
    with tab2:
        st.subheader("Qualifying Bet — Puntata reale per sbloccare il bonus")
        st.markdown("Prima di ricevere la free bet devi piazzare una bet reale. Minimizza la perdita con la lay.")

        col1, col2 = st.columns(2)
        with col1:
            q_stake = st.number_input("Puntata Back (€)", value=10.0, min_value=1.0, step=1.0)
            q_back = st.number_input("Quota Back", value=2.00, min_value=1.01, step=0.05, key="qb")
            q_lay = st.number_input("Quota Lay", value=2.10, min_value=1.01, step=0.05, key="ql")
            q_comm = st.slider("Commissione exchange (%)", 0.0, 10.0, 5.0, 0.5, key="qc") / 100

        with col2:
            r = calc_lay_stake_qualifying(q_back, q_lay, q_stake, q_comm)
            st.metric("Puntata Lay da fare", f"€{r['lay_stake']}")
            st.metric("Se vince BACK", f"€{r['profit_back_wins']}")
            st.metric("Se vince LAY", f"€{r['profit_lay_wins']}")
            st.metric(
                "Perdita qualifying stimata",
                f"€{abs(r['qualifying_loss'])}",
                delta="Costo per sbloccare il bonus",
                delta_color="inverse",
            )

        st.info(
            f"Scegli partite con quote back vicine alle lay (spread basso) per minimizzare la perdita."
        )

    # ── Guida bonus ─────────────────────────────────────────────
    with tab3:
        st.subheader("Principali bonus bookmaker italiani")
        bonuses = pd.DataFrame([
            {"Bookmaker": "Bet365", "Bonus": "€30", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€22"},
            {"Bookmaker": "Unibet", "Bonus": "€40", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€30"},
            {"Bookmaker": "Sisal", "Bonus": "€25", "Tipo": "Rimborso cash", "Efficienza": "~90%", "Profitto stimato": "€22"},
            {"Bookmaker": "Snai", "Bonus": "€15", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€11"},
            {"Bookmaker": "Betfair", "Bonus": "€30", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€22"},
            {"Bookmaker": "William Hill", "Bonus": "€30", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€22"},
            {"Bookmaker": "888sport", "Bonus": "€30", "Tipo": "Free Bet SNR", "Efficienza": "~75%", "Profitto stimato": "€22"},
        ])
        st.dataframe(bonuses, use_container_width=True, hide_index=True)
        total_est = bonuses["Profitto stimato"].str.replace("€", "").astype(int).sum()
        st.success(f"Profitto totale stimato solo dai bonus benvenuto: **€{total_est}** — quasi senza rischio.")
        st.caption(
            "Le efficienze variano in base allo spread back/lay disponibile al momento della qualifying. "
            "Valori realistici, non garantiti."
        )


# ═══════════════════════════════════════════════════════════════
# SURE BET FINDER
# ═══════════════════════════════════════════════════════════════
elif page == "Sure Bet Finder":
    st.title("Sure Bet Finder")
    st.caption("Confronta le quote di più bookmaker per trovare discrepanze con profitto garantito.")

    tab1, tab2 = st.tabs(["Ricerca automatica (API)", "Calcolo manuale"])

    with tab1:
        if not api_key_set:
            st.warning("API key non configurata.")
            st.markdown("""
**Come configurare:**
1. Registrati su [the-odds-api.com](https://the-odds-api.com) — piano gratuito: 500 richieste/mese
2. Copia il file `.env.example` in `.env`
3. Incolla la tua chiave: `ODDS_API_KEY=la_tua_chiave`
4. Riavvia l'app
""")
        else:
            col1, col2, col3 = st.columns(3)
            with col1:
                league = st.selectbox("Campionato", list(SOCCER_LEAGUES.keys()))
            with col2:
                min_profit = st.slider("Profitto minimo (%)", 0.1, 5.0, 0.5, 0.1)
            with col3:
                total_stake = st.number_input("Stake totale (€)", value=100.0, min_value=10.0, step=10.0)

            if st.button("Cerca Sure Bet", type="primary"):
                with st.spinner("Recupero quote in corso..."):
                    resp = fetch_odds(SOCCER_LEAGUES[league])

                if "error" in resp:
                    st.error(f"Errore: {resp['error']}")
                else:
                    events = parse_events(resp.get("data", []))
                    arbs = find_arbitrage(events, min_profit)

                    st.caption(
                        f"Richieste API usate: {resp.get('used', '?')} · "
                        f"Rimanenti questo mese: {resp.get('remaining', '?')}"
                    )

                    if arbs:
                        st.success(f"Trovate **{len(arbs)}** opportunità di arbitraggio!")
                        for arb in arbs:
                            label = f"⚡ {arb['match']} — +{arb['profit_pct']}% profitto garantito"
                            with st.expander(label):
                                stakes = calc_arb_stakes(
                                    arb["home_odds"], arb["draw_odds"], arb["away_odds"], total_stake
                                )
                                col_a, col_b, col_c = st.columns(3)
                                col_a.metric(
                                    f"1 — {arb['home_book']}",
                                    f"€{stakes['stake_home']}",
                                    f"@ {arb['home_odds']}",
                                )
                                col_b.metric(
                                    f"X — {arb['draw_book']}",
                                    f"€{stakes['stake_draw']}",
                                    f"@ {arb['draw_odds']}",
                                )
                                col_c.metric(
                                    f"2 — {arb['away_book']}",
                                    f"€{stakes['stake_away']}",
                                    f"@ {arb['away_odds']}",
                                )
                                st.success(
                                    f"Profitto garantito: **€{stakes['guaranteed_profit']}** "
                                    f"su €{stakes['total_stake']} investiti (+{arb['profit_pct']}%)"
                                )
                    else:
                        st.info(
                            "Nessuna sure bet trovata in questo momento. "
                            "Abbassa la soglia di profitto o riprova tra qualche ora."
                        )

    with tab2:
        st.subheader("Verifica manuale arbitraggio 1X2")
        st.markdown("Inserisci le migliori quote che hai trovato su diversi bookmaker per i tre esiti.")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            m_home = st.number_input("Quota 1 (Casa)", value=2.20, min_value=1.01, step=0.01)
        with col2:
            m_draw = st.number_input("Quota X (Pareggio)", value=3.50, min_value=1.01, step=0.01)
        with col3:
            m_away = st.number_input("Quota 2 (Ospite)", value=3.80, min_value=1.01, step=0.01)
        with col4:
            m_stake = st.number_input("Stake totale (€)", value=100.0, min_value=1.0, step=10.0)

        total_impl = 1 / m_home + 1 / m_draw + 1 / m_away
        margin = (total_impl - 1) * 100

        col_left, col_right = st.columns(2)
        with col_left:
            st.metric("Somma probabilità implicite", f"{total_impl:.4f}")
            if total_impl < 1:
                st.success(f"ARBITRAGGIO RILEVATO: margine = {margin:.2f}%")
            else:
                st.warning(f"Nessun arb — margine bookmaker: +{margin:.2f}%")
                st.caption("Quote too low to arb. Cerca bookmaker con quote più alte per almeno un esito.")

        with col_right:
            if total_impl < 1:
                s = calc_arb_stakes(m_home, m_draw, m_away, m_stake)
                st.metric("Punta su 1", f"€{s['stake_home']}")
                st.metric("Punta su X", f"€{s['stake_draw']}")
                st.metric("Punta su 2", f"€{s['stake_away']}")
                st.metric("Profitto garantito", f"€{s['guaranteed_profit']} (+{s['profit_pct']}%)")


# ═══════════════════════════════════════════════════════════════
# KELLY CALCULATOR
# ═══════════════════════════════════════════════════════════════
elif page == "Kelly Calculator":
    st.title("Kelly Criterion — Gestione Bankroll")
    st.caption(
        "Il Kelly Criterion calcola la frazione ottimale del bankroll da scommettere "
        "per massimizzare la crescita nel lungo periodo."
    )

    col1, col2 = st.columns(2)
    with col1:
        bankroll = st.number_input("Bankroll attuale (€)", value=500.0, min_value=10.0, step=50.0)
        odds = st.number_input("Quota decimale offerta", value=2.10, min_value=1.01, step=0.05)
        true_prob_pct = st.slider(
            "Probabilità reale stimata (%)",
            min_value=1, max_value=99, value=55,
            help="La tua stima della vera probabilità che l'evento si verifichi.",
        )
        kelly_frac = st.select_slider(
            "Kelly frazionale",
            options=[0.25, 0.50, 0.75, 1.00],
            value=0.50,
            help="Usa Kelly 1/4 o 1/2 per ridurre la volatilità del bankroll.",
        )

    with col2:
        true_prob = true_prob_pct / 100
        r = kelly_stake(bankroll, odds, true_prob, kelly_frac)
        impl_prob = 1 / odds * 100

        st.metric("Probabilità implicita nella quota", f"{impl_prob:.1f}%")
        st.metric("Tuo edge stimato", f"{true_prob_pct - impl_prob:.1f}%")

        if r["stake"] > 0:
            st.metric("Kelly pieno", f"{r['kelly_fraction']}% del bankroll")
            st.metric(
                f"Kelly {int(kelly_frac*100)}% → Puntata consigliata",
                f"€{r['stake']}",
                delta=f"EV atteso: +{r['edge']}% per €1 puntato",
            )
        else:
            st.error("EV negativo su questa scommessa.")
            st.warning(
                f"Con probabilità reale {true_prob_pct}% e quota {odds}, "
                f"l'expected value è {r['expected_value_pct']:.1f}%. Non puntare."
            )

    with st.expander("Come funziona il Kelly Criterion"):
        st.markdown(r"""
**Formula:** $f^* = \frac{b \cdot p - q}{b}$

- $b$ = quota − 1
- $p$ = probabilità reale stimata di vincita
- $q$ = 1 − p

**Kelly frazionale**: si usa tipicamente ½ Kelly per ridurre la volatilità e gli errori di stima.

**Regola pratica:**
- Edge > 5% → considera la puntata
- Edge < 2% → tralascia, il margine è troppo sottile
- Edge negativo → non puntare mai
        """)

    st.markdown("---")
    st.subheader("Simulazione crescita bankroll")
    import numpy as np

    n_bets = st.slider("Numero di scommesse simulate", 10, 500, 100)
    if r["stake"] > 0:
        frac = r["actual_fraction"] / 100
        prob = true_prob
        results = []
        bk = bankroll
        for _ in range(n_bets):
            win = np.random.random() < prob
            if win:
                bk *= (1 + frac * (odds - 1))
            else:
                bk *= (1 - frac)
            results.append(round(bk, 2))

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=results, mode="lines",
            line=dict(color="#00cc88", width=2),
            name="Bankroll simulato",
        ))
        fig.add_hline(y=bankroll, line_dash="dot", line_color="gray", annotation_text="Partenza")
        fig.update_layout(
            title=f"Simulazione Monte Carlo ({n_bets} bet)",
            xaxis_title="Bet #",
            yaxis_title="€",
            template="plotly_dark",
            height=300,
        )
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Simulazione casuale a scopo illustrativo. Ogni run produce risultati diversi.")


# ═══════════════════════════════════════════════════════════════
# BET LOG
# ═══════════════════════════════════════════════════════════════
elif page == "Bet Log":
    st.title("Registro Scommesse")

    tab1, tab2 = st.tabs(["Aggiungi scommessa", "Storico"])

    with tab1:
        with st.form("bet_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                f_match = st.text_input("Partita", placeholder="es. Milan vs Inter")
                f_bookmaker = st.text_input("Bookmaker", placeholder="es. Bet365")
                f_odds = st.number_input("Quota", value=2.0, min_value=1.01, step=0.05)
                f_stake = st.number_input("Puntata (€)", value=10.0, min_value=0.5, step=0.5)
            with col2:
                f_type = st.selectbox(
                    "Tipo di bet",
                    ["Free Bet", "Qualifying Bet", "Sure Bet", "Value Bet", "Lay Bet", "Altro"],
                )
                f_result = st.selectbox("Risultato", ["pending", "win", "loss", "void"])
                f_profit = st.number_input(
                    "Profitto/Perdita netti (€)",
                    value=0.0,
                    step=0.5,
                    help="Positivo se hai guadagnato, negativo se hai perso.",
                )
                f_bankroll = st.number_input("Bankroll dopo (€)", value=500.0, step=10.0)
            f_notes = st.text_area("Note (opzionale)", height=60)

            submitted = st.form_submit_button("Salva scommessa", type="primary")
            if submitted:
                if not f_match.strip():
                    st.error("Inserisci il nome della partita.")
                else:
                    save_bet(
                        f_match, f_type, f_bookmaker, f_odds,
                        f_stake, f_result, f_profit, f_bankroll, f_notes,
                    )
                    st.success("Scommessa salvata!")

    with tab2:
        df = load_log()
        if df.empty:
            st.info("Nessuna scommessa registrata.")
        else:
            stats = get_stats(df)
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Profitto totale", f"€{stats['total_profit']}")
            col2.metric("ROI", f"{stats['roi']}%")
            col3.metric("Win rate", f"{stats['win_rate']}%")
            col4.metric("Scommesse", stats["total_bets"])

            st.dataframe(
                df[::-1].reset_index(drop=True),
                use_container_width=True,
                column_config={
                    "profit": st.column_config.NumberColumn("Profitto (€)", format="%.2f"),
                    "odds": st.column_config.NumberColumn("Quota", format="%.2f"),
                    "stake": st.column_config.NumberColumn("Stake (€)", format="%.2f"),
                    "bankroll": st.column_config.NumberColumn("Bankroll (€)", format="%.2f"),
                },
            )

            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Esporta CSV",
                data=csv,
                file_name="scommesse.csv",
                mime="text/csv",
            )
