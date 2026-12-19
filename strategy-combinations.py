#!/usr/bin/env python3
"""
Ac's Combinatorial Strategy Engine
==================================
Ac asked for "a million ways to enter, and when not to." This script proves
where the million comes from: a strategy is not one idea, it is a COMBINATION
of building blocks:

    entry trigger x confirmation filter x market-regime filter x stop type
    x target/exit type x time-of-day window x position-sizing rule

Multiply the choices in each block and you get tens of millions of distinct
rule combinations. Most of them are garbage: incompatible pieces, illegal for
Ac's account (options/shorting/overnight/martingale/no-stop), or mathematically
broken (risking more than $1, reward smaller than risk, scalping into lunch
spreads). This engine enumerates every combination, throws out the invalid
ones with named reasons, scores the survivors, and writes the top 25 valid
combinations for Ac's $50 account to top-strategy-combinations.md.

Account constraints baked in (from plan.md / research-crew.md):
  - $50 Robinhood CASH account, fractional long-only stocks/ETFs
  - $40 core / $10 aggressive sleeve, ~$1 absolute max risk per trade
  - max 3 trades/day, 1 position, daily loss limit -$2.50
  - no options, leverage, shorting, overnight holds, martingale, or no-stop
  - fractional shares have NO stop orders -> every stop is a soft stop
    (price alert + manual exit); if Ac can't watch, there is no trade
  - Ac approves every trade. This script proposes; it never trades.

Run:  python3 strategy-combinations.py
Output: prints counts, writes top-strategy-combinations.md next to this file.
"""

from __future__ import annotations

import heapq
import itertools
import os
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Building blocks. Each block carries the attributes the compatibility rules
# and scoring need. Scores are judgement calls from the strategy library
# (wave 1 + wave 2): evidence strength, beginner fit, cost drag. They rank
# combinations for TESTING at tiny size; they are not profit predictions.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Entry:
    name: str
    style: str          # trend | momentum | breakout | meanrev | range | catalyst | structure
    speed: str          # fast | medium | slow  (how quickly the move happens)
    evidence: float     # 0-10, library evidence grade translated to points
    risk: float         # 1-5, how violent the failure mode is
    plain: str          # one-line plain-English description
    overnight: bool = False   # needs holding overnight -> invalid for Ac now


ENTRIES = [
    Entry("First pullback after a trend leg", "trend", "medium", 8, 2,
          "buy the first orderly dip after a strong move up, when it stops falling and makes a higher low"),
    Entry("VWAP pullback-hold", "trend", "medium", 8, 2,
          "buy a dip down to the day's average price (VWAP) that bounces and holds above it"),
    Entry("EMA 9/20 pullback", "trend", "medium", 6, 2,
          "buy a pullback to the rising 9/20 EMA ribbon in an uptrend"),
    Entry("Relative-strength leader pullback", "trend", "medium", 9, 2,
          "only buy the strongest sector/stock of the day, on its first pullback"),
    Entry("Higher-low structure entry", "structure", "medium", 7, 2,
          "buy when price makes a higher low at support, proving buyers stepped in earlier"),
    Entry("Prior-day-high break-and-retest", "breakout", "medium", 7, 2,
          "buy the retest of yesterday's high after it breaks and holds as support"),
    Entry("Support/resistance flip retest", "structure", "medium", 7, 2,
          "buy the retest of old resistance that now acts as support"),
    Entry("Confirmed support bounce", "meanrev", "medium", 6, 3,
          "buy a bounce off a proven support level after a rejection candle"),
    Entry("Small no-news gap-down fill", "meanrev", "medium", 7, 2,
          "buy a small (-0.25% to -0.50%) no-news gap down in SPY/QQQ after it reclaims VWAP"),
    Entry("Range-low buy with confirmation", "range", "slow", 6, 2,
          "buy the bottom of a sideways range after buyers defend it, sell the middle"),
    Entry("Double-bottom neckline retest", "structure", "slow", 6, 2,
          "buy the retest after a double bottom breaks its neckline"),
    Entry("Bullish engulfing at support", "structure", "medium", 5, 3,
          "buy a bullish engulfing candle that forms exactly at support"),
    Entry("Hammer at support after downtrend", "meanrev", "medium", 5, 3,
          "buy a hammer candle at support after a decline, confirmed by next candle"),
    Entry("Opening-range breakout retest", "breakout", "fast", 5, 4,
          "buy the retest of the first-30-minutes range high after a breakout"),
    Entry("Bull flag breakout retest", "momentum", "fast", 5, 4,
          "buy the retest after a bull flag breaks upward on volume"),
    Entry("Flat-top / ascending-triangle retest", "breakout", "medium", 5, 3,
          "buy the retest of a flat resistance level that kept getting hit"),
    Entry("Gap-and-go continuation", "catalyst", "fast", 5, 5,
          "buy a strong news gap-up that holds above its opening range"),
    Entry("Post-earnings pullback-hold", "catalyst", "medium", 6, 3,
          "buy the first pullback after a good earnings reaction, if it holds"),
    Entry("Sympathy play on sector leader news", "catalyst", "medium", 5, 3,
          "buy a related stock/ETF that hasn't moved yet after a leader's news"),
    Entry("Sector-rotation ETF pullback", "trend", "slow", 7, 2,
          "buy a pullback in the strongest sector ETF while money rotates into it"),
    Entry("Energy headline pullback-hold", "catalyst", "fast", 4, 5,
          "buy a controlled pullback in XLE/XOM after an oil headline spike holds"),
    Entry("Liquidity sweep / failed breakdown reclaim", "meanrev", "fast", 5, 4,
          "buy when price sweeps below support, traps sellers, and reclaims the level"),
    Entry("Capitulation flush reversal (ETF)", "meanrev", "fast", 4, 5,
          "buy an ETF after a panic flush shows exhaustion and reclaims VWAP"),
    Entry("VWAP stretch fade (2-sigma)", "meanrev", "fast", 4, 4,
          "fade an extreme stretch away from VWAP back toward the average"),
    Entry("RSI(2) oversold bounce (daily)", "meanrev", "slow", 6, 3,
          "buy a multi-day oversold ETF bounce signal on the daily chart",
          overnight=True),
    Entry("Anchored VWAP reclaim (from earnings)", "structure", "medium", 6, 2,
          "buy a reclaim of the anchored VWAP from the last earnings day"),
    Entry("Volume-profile value-area rotation", "range", "slow", 5, 2,
          "buy the low edge of the value area, target the point of control"),
    Entry("Donchian 20-day breakout (swing)", "breakout", "slow", 6, 3,
          "buy a 20-day high breakout Turtle-style and ride the trend",
          overnight=True),
    Entry("52-week-high base breakout retest", "breakout", "slow", 6, 3,
          "buy the retest of a 52-week-high base breakout",
          overnight=True),
    Entry("CAN SLIM-style base breakout", "momentum", "slow", 5, 3,
          "buy a growth stock breaking out of a proper base on volume",
          overnight=True),
    Entry("Darvas box breakout", "breakout", "slow", 4, 3,
          "buy a breakout from a tight Darvas box near highs",
          overnight=True),
    Entry("Momentum ignition (HOD break + volume)", "momentum", "fast", 3, 5,
          "chase a high-of-day break with exploding volume"),
    Entry("Parabolic extension chase", "momentum", "fast", 1, 5,
          "chase a vertical parabolic move hoping it keeps going"),
    Entry("Knife-catch / average down", "meanrev", "fast", 0, 5,
          "buy a falling stock repeatedly as it drops, hoping for a bounce"),
    Entry("Inside-bar breakout at level", "structure", "medium", 4, 3,
          "buy an inside-bar breakout that happens at a key level"),
    Entry("Pivot-point bounce (S1/R1)", "range", "medium", 4, 3,
          "buy a bounce off the daily S1 pivot level"),
]


@dataclass(frozen=True)
class Confirmation:
    name: str
    styles: frozenset   # entry styles this confirmation actually supports
    speed: str          # fast | medium | slow (how long it takes to confirm)
    strength: float     # 0-5 points
    plain: str


ALL = frozenset({"trend", "momentum", "breakout", "meanrev", "range", "catalyst", "structure"})
TRENDY = frozenset({"trend", "momentum", "breakout", "catalyst"})
REVERSY = frozenset({"meanrev", "range", "structure"})

CONFIRMATIONS = [
    Confirmation("Higher low + bullish confirmation candle", ALL, "medium", 5,
                 "a higher low and a green confirmation candle print first"),
    Confirmation("VWAP reclaim and hold (5-min close)", ALL, "medium", 5,
                 "price reclaims VWAP and closes a 5-minute candle above it"),
    Confirmation("Volume dry-up on pullback, expansion on bounce", TRENDY | REVERSY, "medium", 4,
                 "selling volume dries up on the dip and buying volume expands on the bounce"),
    Confirmation("Relative volume (RVOL) >= 1.5", TRENDY, "fast", 4,
                 "volume is at least 1.5x normal, so the move has real participation"),
    Confirmation("SPY/QQQ above rising VWAP", TRENDY | {"structure"}, "medium", 5,
                 "the index is above its rising VWAP, so the wind is at our back"),
    Confirmation("VIX falling", ALL, "medium", 4,
                 "fear (VIX) is falling, not spiking"),
    Confirmation("Breadth green (advance/decline positive)", TRENDY | {"structure"}, "medium", 4,
                 "most stocks are green, not just one name"),
    Confirmation("9 EMA above 20 EMA (5-min)", TRENDY, "medium", 3,
                 "the short-term trend ribbon points up"),
    Confirmation("RSI back above 50", TRENDY | {"structure"}, "medium", 3,
                 "RSI reclaims 50, showing momentum flipped back up"),
    Confirmation("MACD histogram turning up", TRENDY, "slow", 2,
                 "the MACD histogram turns up (lagging, so only a supporting vote)"),
    Confirmation("Rejection wick at level", REVERSY, "fast", 4,
                 "a long lower wick shows sellers got rejected at the level"),
    Confirmation("Failed breakdown (sweep + reclaim)", REVERSY, "fast", 4,
                 "price sweeps below the level and reclaims it, trapping sellers"),
    Confirmation("Sector ETF confirming (XLC/XLK green)", TRENDY | {"catalyst"}, "medium", 4,
                 "the whole sector confirms, not just the single name"),
    Confirmation("News catalyst verified from primary source", frozenset({"catalyst"}), "fast", 5,
                 "the headline is verified from a primary source, not a screenshot"),
    Confirmation("No confirmation (enter on signal alone)", ALL, "fast", 0,
                 "no confirmation at all — enter on the raw signal"),
    Confirmation("Indicator-soup confluence (5+ indicators agree)", ALL, "slow", 1,
                 "five or more indicators agree (usually curve-fit comfort, not edge)"),
]


@dataclass(frozen=True)
class Regime:
    name: str
    kind: str           # trend_up | chop | selloff | news | extended | any
    quality: float      # 0-5
    plain: str


REGIMES = [
    Regime("Trending up (SPY/QQQ > rising VWAP, VIX falling)", "trend_up", 5,
           "the market is trending up with fear falling"),
    Regime("Choppy range (flat VWAP, no direction)", "chop", 3,
           "the market is chopping sideways with no direction"),
    Regime("Selling off (below VWAP, VIX rising)", "selloff", 1,
           "the market is selling off with fear rising"),
    Regime("Big news/data day, after the print", "news", 3,
           "it is a big data/news day and we trade only the confirmed reaction after the print"),
    Regime("Extended after multi-day rip into resistance", "extended", 2,
           "the market already ripped for days into resistance, so entries are late"),
    Regime("Oversold bounce inside damaged trend", "extended", 3,
           "it is an oversold bounce inside a damaged bigger trend (Dec 21 setup)"),
    Regime("Quiet low-volatility drift up", "trend_up", 4,
           "it is a quiet, low-volatility drift upward"),
    Regime("High-volatility two-way whipsaw", "chop", 1,
           "volatility is high and price whipsaws both ways"),
    Regime("Pre-market gap regime (before open)", "news", 1,
           "it is pre-market, spreads are wide and moves are fake"),
    Regime("Any regime (no regime filter)", "any", 0,
           "we ignore what kind of day it is"),
]


@dataclass(frozen=True)
class Stop:
    name: str
    width_pct: float    # typical stop distance as % of price; 0 = no stop
    quality: float
    plain: str


STOPS = [
    Stop("Soft stop below pullback/higher low", 1.0, 5,
         "soft stop (alert + manual exit) just below the pullback low"),
    Stop("Soft stop below VWAP", 0.8, 4,
         "soft stop just below VWAP — lose the average price, lose the trade"),
    Stop("Soft stop below structure level", 1.2, 5,
         "soft stop below the support/structure level that proves the idea wrong"),
    Stop("ATR(14) 1x trailing soft stop", 1.5, 3,
         "soft stop one ATR below price, trailing up"),
    Stop("Fixed -1% soft stop", 1.0, 3,
         "fixed soft stop 1% below entry"),
    Stop("Fixed -2% soft stop", 2.0, 2,
         "fixed soft stop 2% below entry"),
    Stop("Wide -4% soft stop ('give it room')", 4.0, 1,
         "wide soft stop 4% below entry to 'give it room'"),
    Stop("Mental stop only (no alert set)", 2.0, 0,
         "a mental stop with no alert — discipline roulette"),
    Stop("No stop at all", 0.0, 0,
         "no stop — hope as a risk plan"),
]


@dataclass(frozen=True)
class Exit:
    name: str
    target_r: float     # target as multiple of risk (R); 0 = open-ended
    kind: str           # fixed | trailing | time | structure | scale | scalp
    quality: float
    plain: str


EXITS = [
    Exit("Fixed 2R target", 2.0, "fixed", 5, "exit at twice the risk (2R)"),
    Exit("Fixed 1.5R target", 1.5, "fixed", 4, "exit at 1.5x the risk"),
    Exit("Fixed 3R target", 3.0, "fixed", 3, "exit at 3x the risk (needs a real trend)"),
    Exit("Scale out: half at 1.5R, rest trailing", 2.0, "scale", 5,
         "sell half at 1.5R, trail the rest"),
    Exit("Trailing stop (structure/ATR)", 0.0, "trailing", 4,
         "trail the stop up and let the trend decide the exit"),
    Exit("Exit at resistance / measured move", 2.0, "structure", 4,
         "exit into the next resistance level, not through it"),
    Exit("Exit at VWAP / range midpoint (mean reversion)", 1.5, "structure", 4,
         "exit back at VWAP or the range midpoint where the bounce usually stalls"),
    Exit("Time stop: no progress in 45-90 min, exit", 1.0, "time", 4,
         "exit if nothing happens in 45-90 minutes — dead money is a cost"),
    Exit("End-of-day flat (12:45 PM PT)", 1.0, "time", 4,
         "be flat by 12:45 PM PT no matter what"),
    Exit("Tiny scalp target (+0.2%)", 0.3, "scalp", 0,
         "scalp for +0.2% (costs eat most of it at $25 size)"),
    Exit("Hold overnight hoping", 0.0, "time", 0,
         "hold overnight hoping it gaps your way"),
]


@dataclass(frozen=True)
class TimeWindow:
    name: str
    quality: float
    scalp_ok: bool
    plain: str


TIMES = [
    TimeWindow("7:00-8:30 AM PT (post-open trend window)", 5, True,
               "enter 7:00-8:30 AM PT, after the opening chaos settles"),
    TimeWindow("10:30 AM-12:00 PM PT (late-morning window)", 4, True,
               "enter 10:30 AM-12:00 PM PT in the second active window"),
    TimeWindow("6:30-7:00 AM PT (opening chaos)", 1, False,
               "enter in the first 30 minutes of opening chaos"),
    TimeWindow("8:30-10:30 AM PT (mid-morning drift)", 3, True,
               "enter mid-morning while the day's direction is set"),
    TimeWindow("12:00-12:45 PM PT (lunch fade zone)", 1, False,
               "enter during the lunch-hour fade when volume dies"),
    TimeWindow("Pre-market (before 6:30 AM PT)", 0, False,
               "enter pre-market into wide spreads"),
    TimeWindow("Any time (no time filter)", 2, True,
               "enter any time of day with no time filter"),
]


@dataclass(frozen=True)
class Sizing:
    name: str
    position_usd: float   # typical position size on the $50 account
    quality: float
    legal: bool           # legal under Ac's guardrails
    plain: str


SIZINGS = [
    Sizing("Fixed fractional: risk $0.40 on ~$20 position", 20, 5, True,
           "use a ~$20 fixed-fractional position, sized from the stop distance"),
    Sizing("Fixed fractional: risk $0.25 on ~$15 position", 15, 5, True,
           "use a ~$15 fixed-fractional position, sized from the stop distance"),
    Sizing("Aggressive sleeve: risk $1-2 on ~$10 position", 10, 3, True,
           "use the $10 aggressive sleeve, risking $1-2 max, never refilled"),
    Sizing("Half-Kelly on journaled edge (later)", 20, 2, True,
           "half-Kelly sizing once 50+ journaled trades prove an edge"),
    Sizing("Full account $50 on one trade", 50, 0, False,
           "put the whole $50 on one trade"),
    Sizing("Martingale: double after every loss", 10, 0, False,
           "double the size after every loss until a win (cliff math)"),
]

MAX_RISK_USD = 2.00        # aggressive-sleeve ceiling; core ceiling is $1
CORE_RISK_USD = 1.00


# ---------------------------------------------------------------------------
# Compatibility rules. Each returns a reason string if invalid, else None.
# Order matters for the invalid-reason tally: first failing rule owns it.
# ---------------------------------------------------------------------------

def entry_confirmation_reason(e: Entry, c: Confirmation) -> str | None:
    if e.style not in c.styles:
        return "confirmation does not support entry style"
    if e.speed == "fast" and c.speed == "slow":
        return "slow confirmation on fast entry (move is gone)"
    if c.name.startswith("No confirmation") and e.risk >= 4:
        return "no confirmation on a high-risk entry"
    return None


def entry_regime_reason(e: Entry, r: Regime) -> str | None:
    if e.overnight:
        return "needs overnight hold (locked for Ac now)"
    if e.name.startswith("Knife-catch") or e.name.startswith("Parabolic"):
        return "never-do entry (knife-catch / parabolic chase)"
    if r.kind == "selloff" and e.style in ("trend", "momentum", "breakout"):
        return "trend/breakout entry into a selloff (long-only account)"
    if r.kind == "chop" and e.style in ("momentum", "breakout"):
        return "breakout/momentum entry in chop (whipsaw machine)"
    if r.kind == "trend_up" and e.style == "meanrev" and "fade" in e.name.lower():
        return "fading a strong uptrend"
    if r.kind == "extended" and e.style in ("momentum", "breakout"):
        return "breakout/momentum chase when already extended"
    if e.style == "catalyst" and r.kind in ("chop",):
        return "catalyst entry with no catalyst regime"
    if r.name.startswith("Pre-market"):
        return "pre-market entry (wide spreads, fake moves)"
    return None


def quad_reason(stop: Stop, ex: Exit, t: TimeWindow, s: Sizing) -> str | None:
    """Rules inside the stop/exit/time/sizing block."""
    if stop.width_pct == 0:
        return "no stop"
    if not s.legal:
        return "illegal sizing (full-account / martingale)"
    if ex.name.startswith("Hold overnight"):
        return "overnight hold exit (locked for Ac now)"
    if ex.kind == "scalp" and not t.scalp_ok:
        return "scalp exit in a dead/chaotic window (spreads eat it)"
    if t.name.startswith("Pre-market"):
        return "pre-market window"
    risk_usd = s.position_usd * stop.width_pct / 100.0
    if risk_usd > MAX_RISK_USD:
        return "risk per trade over $2 ceiling"
    if ex.target_r and ex.target_r < 1.0 and ex.kind != "time":
        return "reward smaller than risk (target < 1R)"
    return None


def entry_quad_reason(e: Entry, stop: Stop, ex: Exit, t: TimeWindow, s: Sizing) -> str | None:
    """Rules between the entry and the stop/exit/time/sizing block."""
    if e.style in ("meanrev", "range") and ex.kind == "trailing":
        return "trailing exit on mean-reversion entry (bounce stalls at the mean)"
    if e.style in ("trend", "momentum") and ex.name.startswith("Exit at VWAP"):
        return "mean-reversion exit on trend entry (cuts the trend at the average)"
    if e.speed == "fast" and ex.kind == "time" and ex.target_r <= 1.0 and "End-of-day" in ex.name:
        return "fast entry held to end of day (give-back machine)"
    if e.risk >= 5 and s.position_usd > 10:
        return "highest-risk entry sized above the $10 sleeve"
    if stop.width_pct >= 4.0 and e.speed == "fast":
        return "wide stop on fast entry (soft stop slips, loss balloons)"
    return None


def score(e: Entry, c: Confirmation, r: Regime, stop: Stop, ex: Exit,
          t: TimeWindow, s: Sizing) -> float:
    """Rank survivors for TESTING at tiny size. Higher = cleaner, better
    evidenced, better fit for a $50 beginner account. Not a profit forecast."""
    pts = (e.evidence * 2.0 + c.strength * 1.5 + r.quality * 1.5
           + stop.quality + ex.quality + t.quality + s.quality)
    pts -= e.risk * 1.2                      # violent failure modes cost points
    risk_usd = s.position_usd * stop.width_pct / 100.0
    if risk_usd > CORE_RISK_USD:
        pts -= 3.0                           # sleeve-size risk, not core
    if ex.target_r >= 2.0:
        pts += 2.0                           # healthy reward:risk
    if e.style in ("trend", "structure") and r.kind == "trend_up":
        pts += 3.0                           # trading with the day's trend
    if e.style in ("meanrev", "range") and r.kind == "chop":
        pts += 3.0                           # reversion in a range regime
    if c.name.startswith("No confirmation"):
        pts -= 6.0                           # raw signals are how beginners bleed
    if c.name.startswith("Indicator-soup"):
        pts -= 4.0                           # curve-fit comfort
    if stop.name.startswith("Mental stop"):
        pts -= 5.0                           # no alert = no stop, emotionally
    if t.name.startswith("Any time"):
        pts -= 2.0                           # time discipline is a real edge
    if r.kind == "any":
        pts -= 3.0                           # regime blindness
    return pts


def describe(e, c, r, stop, ex, t, s, pts) -> str:
    risk_usd = s.position_usd * stop.width_pct / 100.0
    return (
        f"**{e.name}** — {e.plain}, but only when {r.plain} and {c.plain}. "
        f"{t.plain[0].upper() + t.plain[1:]}; {s.plain}; {stop.plain} "
        f"(max loss ~${risk_usd:.2f}); {ex.plain}. "
        f"Score {pts:.1f}."
    )


def main() -> None:
    total = (len(ENTRIES) * len(CONFIRMATIONS) * len(REGIMES) * len(STOPS)
             * len(EXITS) * len(TIMES) * len(SIZINGS))
    invalid: dict[str, int] = {}
    valid = 0
    heaps: dict = {}         # top candidates per entry (keeps top-25 diverse)
    KEEP_PER_ENTRY = 200

    def tally(reason: str, count: int) -> None:
        invalid[reason] = invalid.get(reason, 0) + count

    # Precompute valid stop/exit/time/sizing quadruples once; count the rest.
    quads = []
    quad_total = len(STOPS) * len(EXITS) * len(TIMES) * len(SIZINGS)
    quad_invalid: dict[str, int] = {}
    for stop, ex, t, s in itertools.product(STOPS, EXITS, TIMES, SIZINGS):
        reason = quad_reason(stop, ex, t, s)
        if reason:
            quad_invalid[reason] = quad_invalid.get(reason, 0) + 1
        else:
            quads.append((stop, ex, t, s))

    per_pair = len(REGIMES) * quad_total          # completions after entry+confirm
    per_triple = quad_total                       # completions after +regime

    for e in ENTRIES:
        for c in CONFIRMATIONS:
            reason = entry_confirmation_reason(e, c)
            if reason:
                tally(reason, per_pair)
                continue
            for r in REGIMES:
                reason = entry_regime_reason(e, r)
                if reason:
                    tally(reason, per_triple)
                    continue
                # Quad-internal invalids repeat for every valid triple.
                for qreason, qcount in quad_invalid.items():
                    tally(qreason, qcount)
                for stop, ex, t, s in quads:
                    reason = entry_quad_reason(e, stop, ex, t, s)
                    if reason:
                        tally(reason, 1)
                        continue
                    valid += 1
                    pts = score(e, c, r, stop, ex, t, s)
                    item = (pts, e.name, c.name, r.name, stop.name, ex.name,
                            t.name, s.name, e, c, r, stop, ex, t, s)
                    heap = heaps.setdefault(e.name, [])
                    if len(heap) < KEEP_PER_ENTRY:
                        heapq.heappush(heap, item)
                    elif pts > heap[0][0]:
                        heapq.heapreplace(heap, item)

    assert valid + sum(invalid.values()) == total, (
        valid, sum(invalid.values()), total)

    # Diversity filter: top 25 must not be 25 near-duplicates. Max 2 per
    # entry, max 1 per (entry, regime) pair.
    ranked = sorted((i for h in heaps.values() for i in h), key=lambda x: -x[0])
    top25, per_entry, seen_pair = [], {}, set()
    for item in ranked:
        e_name, r_name = item[1], item[3]
        if per_entry.get(e_name, 0) >= 2 or (e_name, r_name) in seen_pair:
            continue
        top25.append(item)
        per_entry[e_name] = per_entry.get(e_name, 0) + 1
        seen_pair.add((e_name, r_name))
        if len(top25) == 25:
            break

    print(f"Building blocks: {len(ENTRIES)} entries x {len(CONFIRMATIONS)} confirmations "
          f"x {len(REGIMES)} regimes x {len(STOPS)} stops x {len(EXITS)} exits "
          f"x {len(TIMES)} time windows x {len(SIZINGS)} sizing rules")
    print(f"Total combinations generated: {total:,}")
    print(f"Valid after compatibility + account filtering: {valid:,} "
          f"({valid / total:.1%} survive)")
    print(f"Invalid: {total - valid:,}")
    for reason, count in sorted(invalid.items(), key=lambda kv: -kv[1]):
        print(f"  - {reason}: {count:,}")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "top-strategy-combinations.md")
    lines = [
        "# Top Strategy Combinations — the Million Ways, Filtered",
        "",
        "Generated by `strategy-combinations.py` (rerun it any time; it is deterministic).",
        "",
        f"- Building blocks: **{len(ENTRIES)} entry triggers × {len(CONFIRMATIONS)} confirmation filters "
        f"× {len(REGIMES)} regime filters × {len(STOPS)} stop types × {len(EXITS)} exits "
        f"× {len(TIMES)} time windows × {len(SIZINGS)} sizing rules**",
        f"- **Total distinct rule combinations generated: {total:,}**",
        f"- **Valid after compatibility + Ac-account filtering: {valid:,}** "
        f"({valid / total:.1%} survive — the rest are incompatible, illegal for the "
        f"$50 cash account, or mathematically broken)",
        "",
        "## Why combinations die (invalid tally)",
        "",
    ]
    for reason, count in sorted(invalid.items(), key=lambda kv: -kv[1]):
        lines.append(f"- {reason}: {count:,}")
    lines += [
        "",
        "## Top 25 valid combinations for Ac's account",
        "",
        "Ranked by evidence, compatibility, defined risk, and beginner fit — "
        "for *testing at tiny size with Ac's approval*, not profit promises. "
        "Diversity-filtered (max 2 per entry) so the list teaches 25 different "
        "shapes of trade, not one trade 25 ways. Every stop is a soft stop "
        "(alert + manual exit) because fractional shares have no stop orders.",
        "",
    ]
    for i, item in enumerate(top25, 1):
        pts, _, _, _, _, _, _, _, e, c, r, stop, ex, t, s = item
        lines.append(f"{i}. {describe(e, c, r, stop, ex, t, s, pts)}")
    lines += [
        "",
        "## The honest point",
        "",
        f"{total:,} combinations exist, {valid:,} are even legal/sane, and the crew "
        "will still only test **one core stack** in week one (relative-strength "
        "leader + first pullback + VWAP hold). More combinations do not mean more "
        "money: every extra rule you add is another chance to curve-fit the past. "
        "The money skill is selection and discipline — picking the few combinations "
        "that fit the day's regime, sizing them so a loss is boring, journaling "
        "every result, and benching what the data says doesn't work. The million "
        "ways are the map; Ac still only walks one road at a time.",
        "",
    ]
    with open(out, "w") as f:
        f.write("\n".join(lines))
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
