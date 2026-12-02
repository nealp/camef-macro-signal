# The trading strategy, explained simply

## Part 1: What we're trying to do (our goals)

### The big question
When the government publishes economic news (a jobs report, inflation numbers, GDP), the stock market moves. **Can a computer that reads the news predict where the S&P 500 will go better than one that only looks at past prices?**

### The specific hypothesis
> Does adding the announcement text lower the forecast error (MSE) for the next 35, 70 or 140 five-minute S&P 500 bars, compared with the same model with the text removed?

### Our goals, in order
1. **Check the paper's claim (done).** CAMEF, a 2025 paper, says reading the news makes forecasts 10–81% better. We reran the authors' own code. Result: **the claim didn't hold up.** With and without text performed about the same, and feeding the model the *wrong* day's news didn't hurt it.
2. **Try better, newer models (partly done).** Perhaps CAMEF just used weak parts, so we tried newer text readers (FinBERT, BGE-Small) and newer price forecasters (Chronos-2, TimesFM 3). Result so far: **the text still doesn't reliably help.**
3. **Check whether it would make money (exploratory).** Forecast accuracy is one thing, and profit is another. We built a very simple trading rule to see whether any forecast could pick good days to buy. **This file explains that rule.**
4. **Decide for our own project (EventTSLM).** Should we build a "read the news" component into our model? Based on goals 1–3, **not on CAMEF's evidence.**

---

## Part 2: A few words you need

| Word | Plain meaning |
|---|---|
| **S&P 500** | One number that tracks the 500 biggest US companies, i.e. "the market." |
| **Bar** | A 5-minute snapshot of the price, with 4 numbers: **O**pen (start), **H**igh, **L**ow and **C**lose (end). |
| **Basis point (bp)** | 1/100th of a percent. **100 bps = 1%.** If you make 10 bps on $10,000, you made $10. |
| **Going long** | Buying, so you profit if the price goes **up**. |
| **Staying flat** | Doing nothing. You make $0 and lose $0. |
| **Trading cost** | What it costs to buy and sell (fees and the bid/ask gap). We test 0, 2, 5 and 10 bps per round trip. |

---

## Part 3: The trading rule, step by step

Think of it as a game you play **once per announcement day**.

**The night before.** The model looks at recent price bars and forecasts the next **140 bars**. That covers the whole announcement day (9:30 a.m.–4:10 p.m.) plus the next morning until about 2:20 p.m.

**The decision.** It's one question:
> "Does the model think the price at the **end** of those 140 bars will be **higher** than at the **start**?"

- **Yes →** buy (go long).
- **No →** do nothing that day (stay flat). We never bet on the price falling.

**If we buy:**
- **Buy** at the start of the **second** bar (9:35 a.m.). We wait one bar to be conservative.
- **Sell** at the end of the 140th bar (about 2:20 p.m. the next day).
- **Pay** the trading cost once.

**Keep it fair:**
- **One trade at a time.** If two announcements fall close together, we skip the second one so trades never overlap.
- **Only unseen dates.** The model learned from **2008–2018**, chose its settings on **2019–2021**, and was tested on **2022–April 2024**, dates it had never seen.
- **Same days for everyone.** All strategies are scored on the same **137** test days, and the average counts the flat days as 0.

**Compared against two dumb strategies:**
- **Stay flat:** never trade. Always 0.
- **Always long:** buy on every one of the 137 days, no thinking.

### A worked example
- The model forecasts the price will end **higher** → **buy** at 9:35 a.m.
- The S&P goes from 4,000 to 4,020 by 2:20 p.m. the next day. That's +0.5% = **+50 bps**.
- Subtract a 5 bp cost → **+45 bps** for that trade.
- On a day the model says "lower," we sit out → **0 bps**.
- Average all 137 days → the strategy's score.

---

## Part 4: What happened

### Price-only models (no news text)

Average bps per opportunity on the 137 test days. Higher is better.

| Strategy | Trades taken | Win rate | Before costs | After 5 bp cost |
|---|---:|---:|---:|---:|
| Stay flat | 0 | — | 0.0 | 0.0 |
| Always long | 137 | 53% | −0.8 | **−5.8** |
| Chronos-2 | 88 | 60% | +17.0 | **+13.8** |
| Chronos-2, adjusted* | 18 | 67% | +8.1 | **+7.5** |
| TimesFM 3 | 78 | 56% | +1.4 | **−1.4** |
| TimesFM 3, adjusted* | 31 | 58% | +0.3 | **−0.8** |

*"Adjusted" means a small correction was trained on top of the forecast, the same ridge head used in the encoder experiments, without text.

**In plain English:**
- **Chronos-2 looked best.** It made about +14 bps per opportunity after costs. But our 95% interval runs from **−3 to +30 bps**, which includes losing money. **Not proven.**
- **Adjusted Chronos-2** was more consistently positive (+2 to +14 bps), but it only traded **18 times**, which is too few to trust.
- **TimesFM 3** basically broke even or lost.

### Did adding the news text help the trading?

Same rule, but FOMC days are removed, which leaves 134 days. After a 5 bp cost:

| Model | With news | Without news | With the *wrong* day's news |
|---|---:|---:|---:|
| BGE-Small + Chronos-2 | +11.6 | **+12.4** | +8.5 |
| BGE-Small + TimesFM 3 | **+8.5** | +1.2 | +2.4 |
| FinBERT + Chronos-2 | +6.6 | **+12.4** | +8.7 |
| FinBERT + TimesFM 3 | **+5.7** | +1.2 | +0.3 |

**In plain English:** sometimes the news helped and sometimes it hurt. The best case, BGE-Small + TimesFM 3, earned +7 bps more with news, but its interval runs from about −0.2 to +16 bps, so it **could be zero.** No result here proves that the news makes the trading better.

---

## Part 5: Why you shouldn't trade this tomorrow

1. **You can't buy "the S&P 500 index" itself.** You'd trade an ETF (like SPY) or futures, which have their own prices, spreads and fills. We didn't model those.
2. **Small sample.** 137 days over about 2 years. One lucky month can swing the result.
3. **We looked at a lot of things.** Many models × many horizons × many costs means something will look good by chance. These are **exploratory** results, not proof.
4. **We picked the 140-bar horizon because it looked best in earlier tests.** That's mild cherry-picking, so the results need confirming on new data.
5. **The news summaries were written after the fact** by the paper's authors with an AI model, so they might contain hints that weren't public at 8:30 a.m.

---

## Part 6: The one-paragraph summary

We asked whether reading economic news helps predict the stock market. The paper that claimed it does didn't hold up when we reran it. Newer AI models didn't change that. As a sanity check, we turned the forecasts into a simple rule: "buy if the model expects the price to rise over the next day and a half, otherwise do nothing." One price-only model (Chronos-2) looked promising, earning about 0.14% per opportunity after costs, but the uncertainty is too wide to call it real. Adding the news didn't reliably improve it. **Next step:** test on new dates and real tradable prices before believing any of it.

---

**Sources:** [`MACRO_SIGNAL_HYPOTHESES.md`](MACRO_SIGNAL_HYPOTHESES.md) (H4), [`_local/macro_benchmark/chronological_140_audit.json`](_local/macro_benchmark/chronological_140_audit.json), [`_local/macro_benchmark/recompute_signal_audit.py`](_local/macro_benchmark/recompute_signal_audit.py) (the exact rule in code), [`_local/macro_benchmark/author_matrix/chronological_non_fomc/index_trading_diagnostic.json`](_local/macro_benchmark/author_matrix/chronological_non_fomc/index_trading_diagnostic.json)
