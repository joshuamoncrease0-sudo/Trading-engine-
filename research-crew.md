# Ac's Trading Research Crew Playbook

Created: 2026-12-19
Account: $50 starting capital on Robinhood (account creation/funding planned Dec 20, 2026; first session Dec 21)
Companion file: `workspace/trading/plan.md`

## The honest math (read first)

- Ac's stretch goal is about **$7 profit/day**. On a $50 account that is **14% per day** — a goal to grow *into*, not a starting quota. At $100 it's 7%/day, at $350 it's 2%/day, at $700 it's 1%/day. The goal doesn't die; it gets funded by compounding and future deposits.
- At ~$1 risk per core trade, +$7/day means **+7R net per day** (R = dollars risked). Even at a strong 2:1 reward:risk, that needs roughly a 67% win rate across 7 trades a day. A genuinely good beginner outcome (~50% wins at 1.5:1) is worth about **+$0.25/trade expected** — small, real, and how the account survives to grow.
- **$50 → $300 by Dec 25** is +500% across only four sessions (Dec 21, 22, 23, and a shortened Dec 24; market closed Dec 25) — about +57%/day compounded. Treat it as a dream outcome, never a plan. Planning around it forces the oversized bets that blow up small accounts.
- **Scoreboard for month 1:** core intact, zero rule breaks, every trade journaled, max drawdown under ~10%. Ending January near $48–$55 with clean process is a strong start. Weekly stretch target: **+2–5%/week**, judged weekly, not daily.
- Caterra's Feb 4 birthday money lives **outside** the trading account. Trading profits are a bonus skimmed into savings; the gift never depends on winning by a deadline.

## Crew roles

Four research lenses, one decision-maker (Ac):

1. **News / Catalyst researcher** — builds the watchlist and flags danger times. Scans market mood (SPY/QQQ pre-market, VIX), scheduled economic releases, earnings from liquid companies, and verified company catalysts (company press release, SEC 8-K, exchange/regulator notice). News is a risk filter and watchlist generator, not a prediction machine. A social-media post is not verification.
2. **Technicals / Price-action researcher** — turns watchlist names into setups with levels. Marks prior-day high/low/close, pre-market high/low, nearest daily support/resistance, and round numbers; after the open adds VWAP and opening range. Defines entry trigger, stop, target, and invalidation. If the first realistic target offers under 1.5R, the proposal is *no trade*.
3. **Risk manager / Devil's advocate** — owns position sizing and the kill-switches. Checks every proposal against the hard rules below, argues the bear case, and can veto any trade that breaks a rule. Protects the $40 core; the $10 aggressive sleeve is the only money allowed to die.
4. **Tools / Plugins researcher** — keeps the stack lean and cheap (see Plugin recommendations). No paid tool gets connected without Ac's explicit approval and a stated price.
5. **Coordinator (Muse)** — runs the pre-market routine, merges the lenses into at most 2–3 proposals, presents them to Ac, places only approved orders, monitors exits, and keeps the journal.
6. **Ac** — funds the account, approves or passes on every trade (including the stop/target exits, approved upfront), and learns from the journal. No approval = no trade.

Crew rule: **News creates the watchlist. Liquidity decides eligibility. Price action decides entry. Risk rules decide size. Ac decides approval. If any one is missing, pass.**

## Hard guardrails (from plan.md, non-negotiable)

- **$40 core / $10 aggressive sleeve**, tracked separately in the journal. Sleeve is **never refilled from core**. If it hits $0 it's dead; it can only be reborn from realized core profits above $60, capped at $10. Sleeve wins above $15 get skimmed to core/birthday savings.
- **Cash account only.** No margin, no Robinhood Gold ($5/month = 10% of the account monthly), no shorting, no leveraged ETFs, no meme coins.
- **Core risk ≤ $1/trade** (drop to $0.50 if account falls below $40). **Aggressive risk ≤ $2/trade**, max 1 aggressive trade/day, only from sleeve balance.
- **Daily loss limit: −$2.50** (or 2 consecutive losses, whichever first) → done for the day, app closed. No revenge trades, no quota-chasing.
- **Daily profit lock: +$3** → strongly consider stopping; never increase size after hitting it. Green days get protected, not pressed.
- **Max 3 trades/day total** (≤2 core + ≤1 aggressive), **1 open position at a time**.
- **Weekly loss stop: −$5 (10%)** → done for the week, journal review before next session. Two red weeks in a row → halve risk until a green week.
- **Account floor $40** → sleeve frozen, core risk halves, full review. **$35** → full pause; paper/journal only until plan reset with Ac.
- **No options** until: 30+ journaled stock trades, 4 consecutive weeks of zero rule breaks, and Ac can explain theta/IV crush/breakeven unprompted. (One $0.10 option contract costs $10 — the whole sleeve — and can expire worthless.)
- No averaging down. No chasing extended moves. No overnight holds initially (gaps jump stops). Regular hours only; pre-market is for observation, not execution.
- **Settlement reality:** stocks settle T+1 and Robinhood cash accounts can't trade with unsettled funds, so the same dollars can't be recycled repeatedly intraday. Max deployed per day = settled cash at the open. This caps overtrading — it's secretly protective. (The old pattern-day-trader rule was replaced in June 2026, but margin still needs $2,000 equity, so it's irrelevant at $50. Stay cash.)
- **Birthday withdrawal deadline:** close gift-earmarked positions by Jan 26–27, 2027, start the free ACH by Jan 28 at the latest (settlement + up to 5 business days transfer before Feb 4). No instant-withdrawal fee (1.75%, min $1).

## Watchlist criteria

A name must pass **all** of these to be proposed:

**Liquidity (core)**
- Price preferably **$15+**; avoid under $10 for core, never under $5 anywhere
- Average daily volume ≥ **1M shares** (prefer 5M+); dollar volume ≥ $50M/day
- Bid-ask spread preferably $0.01–$0.03 and ≤ ~0.10% of price; hard reject above ~0.20%
- Large, established company or major ETF; no frequent halts, no recent reverse split, no fresh dilution offering
- Relative volume above ~1.2–1.5× for breakout setups

**Catalyst**
- Verified reason it's moving: earnings/guidance, major contract, buyback, regulatory decision, material 8-K — traceable to company/SEC/exchange/reputable news
- Not already exhausted: reject names already up 20–50%+ pre-market, vertical spikes with no consolidation, or gaps on thin volume
- Broad market not fighting the direction (don't buy a gapper into a SPY/QQQ selloff)

**Setup (long-only initially)**
1. **VWAP pullback in an uptrend (preferred):** above VWAP, higher highs/lows on 5-min, 9 EMA > 20 EMA; enter only after a higher low near VWAP/EMA support confirms (5-min close above pullback candle's high). Stop below pullback low. Target prior intraday high, then next resistance. Invalidation: 5-min close below VWAP + 20 EMA, or no progress in ~45–90 min.
2. **Opening-range breakout + retest:** mark first 15–30 min range, wait until at least ~6:45–7:00 AM PT; enter on a retest that holds above the range high, not on the breakout candle. Don't chase if already >0.3–0.5% above the retest level. Stop below retest low. Target nearest of prior-day high / pre-market high / round number / measured move.
3. **Support bounce / level reclaim (secondary):** only at obvious repeated support, after confirmation (higher low or strong reclaim close), never catching the first touch. Requires ≥2R because it's countertrend.

**Indicators (max):** VWAP, 9/20 EMA, volume bars, ATR optional. Daily chart for levels, 15-min for structure, 5-min for triggers. No 1-minute decisions.

**Automatic passes:** penny/low-float pumps, unexplained spikes, social-media rumors, earnings-day core trades, binary FDA bets, major data release in the next 5–15 minutes, Ac tired/rushed/emotional, or the only reason to trade is the $7/day or $300 target. A calendar goal is not a catalyst.

**Fractional-share note:** fractional positions reportedly can't use Robinhood stop-loss orders (whole shares only) — verify in the app during setup. Until confirmed, fractional trades use a **soft stop**: price alert at the stop level + manual sell, and only when Ac can monitor and act. Ac approves the full plan (entry, stop, target) upfront so exits never need emergency approval.

## Daily pre-market routine (Pacific; open 6:30 AM PT)

**Night before (~6:00 PM PT, 15 min)**
- Tomorrow's economic calendar: release names, times PT, impact. Write down "danger times."
- Earnings before tomorrow's open / after today's close; holiday or early close?
- Decide: trade day, watch-only day, or skip day. Watchlist max 3 names.

**5:00 AM — Market mood (10 min)**
- SPY/QQQ pre-market %, VIX direction, major overnight headlines.
- One sentence: "Market mood is risk-on / risk-off / mixed / waiting on data because ___."

**5:15 AM — Scheduled events**
- 5:30 AM data release? 7:00 AM release after the open? Which liquid names reported earnings, and did guidance help or hurt? Any watchlist name reporting after today's close?

**5:30 AM — Data window (when applicable)**
- No trades on the first reaction. Compare actual vs. forecast; watch whether SPY/QQQ hold or reverse over 5–10 minutes.

**5:40 AM — Gapper/catalyst scan**
- For each candidate: exact catalyst + verification source, liquidity/spread check, pre-market volume vs. normal, already extended?, dilution/halt warnings?, market support?
- Output: **max 2 primary candidates + 1 backup.**

**5:55 AM — Proposal cards to Ac** (format below). No card, no trade.

**6:15 AM — Final check**
- Futures reversed? Candidate still holding? New news? Spread still tight? Ac awake, calm, explicitly approving? No brand-new tickers after 6:15 AM.

**6:30 AM — Open**
- Observe first 5–15 minutes; avoid market orders in opening chaos; use limit orders. If price invalidates the plan, pass — don't chase.

**7:00 AM — Mid-morning data check** (when applicable)
- No new position into the print; if in a trade, follow the predefined stop/exit.

**After session — 10-minute journal** (format below).

### First week: Dec 21–24, 2026 (researched Dec 19; re-verify each evening)

- **Mon Dec 21:** Regular session 6:30 AM–1:00 PM PT. Nasdaq-100 reconstitution effective before open (not a fresh buy signal — funds rebalance around prior close). No verified mega-cap earnings catalyst. **Treat as a learning/observation day.**
- **Tue Dec 22:** Paychex (PAYX) earnings before open (watch, no obligation). **Consumer Confidence 7:00 AM PT** — 30 min after open; don't enter fresh at 6:55–7:05 AM. KB Home (KBH) reports after close (don't hold into it accidentally).
- **Wed Dec 23:** Main macro morning — **PCE + GDP third estimate 5:30 AM PT**. No pre-market hero trades into the print; reassess near the open. (Durable goods / new home sales also appeared on some calendars — re-check Dec 22 evening.)
- **Thu Dec 24:** **Early close 10:00 AM PT.** Jobless claims timing conflicted across calendars — verify Dec 23. Optional, defensive, thin session; never a "make up losses" day.
- **Fri Dec 25:** Market closed.

Free sources: NYSE hours/holidays (nyse.com/trade/hours-calendars), Nasdaq earnings calendar (nasdaq.com/market-activity/earnings — some dates estimated, confirm with company), SEC EDGAR for 8-Ks, Forex Factory calendar (set to Pacific, USD/high-impact) cross-checked with BEA/BLS/Fed, TradingView free screener/charts, Finviz free (delayed). No paid scanners — a $39.50/month tool would eat most of the account.

## Trade proposal format

Every proposal to Ac uses this card. Ac replies approve/pass; silence = pass.

```
TICKER — [core / aggressive] — Setup: [VWAP pullback / ORB retest / support reclaim]
Thesis (1 sentence): ...
Catalyst + source: ...
Market mood: risk-on / risk-off / mixed — SPY __%, QQQ __%
Levels: prior-day H/L/C __/__/__ · pre-market H/L __/__ · resistance __ · support __
Entry trigger: [exact condition] · Entry zone: $__–$__ (do not chase above $__)
Target: $__ (why: prior high / resistance / round number)
Stop: $__ (why: below pullback low / inside range) · Soft stop alert set: yes/no
Size: $__ fractional (≈__ shares) · Max loss if stopped: ~$__ · Potential gain: ~$__ · R:R __:1
Danger times: [data release / earnings / early close]
Idea expires: [time] · Invalidation: [condition]
Devil's advocate: [strongest reason this fails]
```

Position size formula: **shares = dollars risked ÷ (entry − stop)**, capped by sleeve size. If the formula wants more than the sleeve allows, trade smaller and risk less — never widen size to "use" the full $1.

## Journal format

One entry per trade, plus a daily line even on no-trade days:

```
Date: ____  Account start: $__  Core: $__  Sleeve: $__
Market mood: ____  Danger times: ____
Trade #: __  Ticker: __  Sleeve: core/aggressive  Setup: __
Thesis: __  Catalyst/source: __
Planned: entry __ / stop __ / target __ / size $__ / max loss $__ / R:R __
Actual: entry __ @ __:__ PT / exit __ @ __:__ PT / P&L $__ (__R)
Followed plan? Y/N — if N, what happened: __
Lesson (1 sentence): __
Rule breaks today: __  Daily P&L: $__  Trades taken: __/3
Tomorrow: watch / skip because __
```

Weekly review (weekend, 20 min): win rate, average R, biggest rule break, sleeve balance, skim 50% of weekly net profits to birthday savings after settlement, adjust risk size only per the hard rules.

## Plugin recommendations

Researched Dec 19, 2026 from connector docs. Nothing signed up for, connected, or paid for. Note: three of four docs state **no cost** — that does not mean free; confirm any price at the consent screen before agreeing.

1. **Robinhood connector — connect Dec 20, the only "now."** Only one of the four that places orders (stocks/options/crypto, OCO take-profit + stop-loss, order preview). Real-time quotes, Level 2, fundamentals, financials, analyst ratings, earnings calendar, SEC filings, scanner, technical indicators (RSI/MACD/Bollinger/MAs/ATR/VWAP), watchlists, price alerts. After connecting: verify the account is agent-tradable and **manual trade approval is on**, so every order waits for Ac.
2. **SentiSense — later, only if confirmed free/cheap.** Unique value is sentiment scores and a Market Mood index, but quotes are **15 minutes delayed** (useless for intraday timing) and its A–F rating is a black box a beginner may over-trust.
3. **Financial Datasets — later.** Deep fundamentals (statements, SEC sections, insider/institutional holdings, macro), but massive overkill at $50 and overlaps Robinhood's built-in financials/SEC tools. Revisit for long-term company picking with a bigger account.
4. **Wendy — skip at this account size.** Costs **$10/month after a 7-day trial** = 20% of the account monthly, equal to the entire aggressive sleeve. Its gamma/options tooling assumes a strategy Ac doesn't have yet. Revisit only around $1,000+ account size with a proven technical approach, and only with Ac's explicit approval.

**Free stack is enough for Dec 21:** Robinhood connector + web/finance search for news and earnings context (use Robinhood real-time quotes for actual entry/exit decisions) + TradingView free charts. Every extra plugin either duplicates that stack, has delayed data, hides its price, or costs as much as the sleeve.

## One-line version

*Risk $1 to learn, cap the day at −$2.50, let the $10 sleeve be the only place that can die, and let $7/day be the goal the account grows into — not the quota it starts with.*
