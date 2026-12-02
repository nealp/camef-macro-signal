# CAMEF reproduction: project pitch

Research Lead 2, 2026-11-24 23:10. Plain-language summary for the CEO. Every number is ours unless marked "paper", and each carries its validation status.

## The question

CAMEF (KDD 2025) forecasts the S&P 500 in five-minute bars after macroeconomic announcements, using the announcement text together with the price history. Its Table 3 says that removing the text makes the forecast worse: by 34 percent at 35 bars, 81 percent at 70 bars and 10 percent at 140 bars. Before borrowing that idea for EventTSLM, the CEO asked whether the authors' own experiment holds up.

## The answer

It does not hold up. We ran the authors' code on the authors' data, with and without the text, 69 training runs in all, and found no dependable benefit from the text. At 35 bars, the horizon the question names, and at 70 bars, which model wins changes with the random seed. At 140 bars the with-text model is ahead in 5 of 6 comparisons (three with shuffling, three with longer training). That is suggestive and not established: chance alone gives such a count about one time in nine, and the lead does not depend on what the announcement says.

## What we found, with numbers

1. The published training command does not work as published.
- Paper: error 0.00049 with text and 0.00074 without, at 35 bars.
- Ours with the published command and the published 10 passes over the data: 0.0100 to 0.0129 with text and 0.0063 to 0.0110 without. Both are about 9 to 26 times worse than the paper, and which one wins changes with the random seed.
- Even on the announcements they were trained on, these models are 24 to 44 times worse than a forecast that repeats the last bar. After the paper's 10 passes the published command has not learned the task.
- Status: 33 runs, per-example outputs saved, independently verified (CONFIRMED WITH NOTES).

2. Two changes make the code work, and neither is written in the paper or in the instructions.
- Shuffling. The authors' first code release shuffled all announcements at random before splitting them into training and test sets, and never recorded the shuffle. The current instructions leave the shuffle out. With it put back, the code reaches the paper's accuracy in 10 passes.
- Training three times longer. Without the shuffle, 30 passes instead of 10 also reach the paper's accuracy at all three horizons.
- Which of these the authors used is not recorded. Shuffling has the most direct support, because it was the default in their first code release. Longer training is not ruled out, and the released model does not tell the two apart. If it was shuffling, the paper's test set cannot be rebuilt by anyone.
- Status: the code history and the shuffled runs are independently verified. The 30-pass runs are independently verified as well (CONFIRMED WITH NOTES). What the authors actually did is not known.

3. With either change, the text still does not help reliably.

| setting | horizon | paper says the text lowers the error by | our three seeds, with text against without |
|---|---|---|---|
| shuffled, 10 passes | 35 bars | 34% | 56% higher, 54% lower, 44% lower |
| shuffled, 10 passes | 70 bars | 81% | 227% higher, level, 45% higher |
| shuffled, 10 passes | 140 bars | 10% | 19% lower, 5% lower, 24% higher |
| published split, 30 passes | 35 bars | 34% | 41% higher, 4% lower, 10% lower |
| published split, 30 passes | 70 bars | 81% | 34% higher, 34% lower, 21% higher |
| published split, 30 passes | 140 bars | 10% | 1% lower, 3% lower, 12% lower |

- Under the shuffle the with-text model wins 2 of 3 times at 35 bars, never at 70 bars and 2 of 3 times at 140 bars. The paper's biggest claim, at 70 bars, fails in all three seeds here and again with 30 passes. (The 35 and 70 bar shuffled runs of a seed use the same test set.)
- With 30 passes at 35 bars it loses clearly once and wins narrowly twice. At 70 bars it loses twice and wins once. At 140 bars it wins all three times, by 1, 3 and 12 percent. With the shuffled runs that makes 5 wins in 6 at 140 bars, the one horizon where our runs lean the paper's way. Even there the rule we fixed in advance is met in neither setting (it asks for three wins with two of them clear), and the wrong-text test in finding 5 shows the lead has nothing to do with what the announcement says.
- Status: the reading rule was written down before the numbers were seen. All 36 runs in this table are independently verified (CONFIRMED WITH NOTES).

4. We can reproduce one of the paper's two 35-bar numbers by training, and it is the one without the text.
- Without text, 30 passes: 0.00066 to 0.00082 (paper 0.00074).
- With text, 30 passes: 0.00069 to 0.00093 (paper 0.00049).
- The authors' released with-text model: 0.00047.
- So the paper's 34 percent is the distance between the authors' released model and a model we train ourselves, and it is about the same distance whether our model reads the text or not.
- At 140 bars, 30 passes land close to both of the paper's numbers: 0.00113 to 0.00130 with text (paper 0.00108) and 0.00128 to 0.00131 without (paper 0.00120). Two of the three shuffled runs are as close.
- At 70 bars our no-text model reaches 0.00068 to 0.00118. The paper's no-text number there is 0.00340, about three to five times worse, and no finished run of ours comes near it.
- Status: independently verified in the two follow-ups (CONFIRMED WITH NOTES).

5. The model does not care which announcement it reads. We gave each test case the text of a different announcement. The error of the shuffled with-text models changed by -9.6 to +5.8 percent, up as often as down. Where the with-text model was ahead, it stayed ahead with the wrong text. The nine models trained for 30 passes behave the same way (-1.7 to +3.5 percent), including the 140-bar model that was 12 percent ahead. The one exception is the authors' own released 140-bar model, which gets 5 to 8 percent worse with the wrong text. It may simply remember the text and price pairs it was trained on, and the release does not let us tell.
- Status: a labeled diagnostic and not the paper's experiment. All 36 evaluations on our own models are independently verified. The verifier added a limit: in the 30-pass models the text changes the forecast only a little, so part of this result is a text path that does little.

6. Nothing beats the simplest baseline. A forecast that just repeats the last price bar has a lower error than every model here, including the authors' released one (for example 0.00032 against 0.00047 at 35 bars).
- Status: computed on the same test cases in the same units. Independently verified.

7. The authors' released model does produce the error size the paper reports (0.00047 against the paper's 0.00049 at 35 bars). But how that model was trained is not recorded, so this is agreement with their weights, not a clean test.
- Status: independently verified (CONFIRMED WITH NOTES).

## What it means for EventTSLM

- Do not adopt CAMEF's text component on the strength of its Table 3.
- This result is about intraday index moves after macro announcements. It says nothing about whether earnings-release text predicts EventTSLM's daily target.
- Two cheap checks changed the picture more than the headline experiment did: a repeat-the-last-value baseline, and feeding the model the wrong text. Both belong in any future text experiment.

## Cost

376 GPU-hours on the university cluster (Unity, GTX 1080 Ti) for 69 training runs and 108 evaluation jobs. No Colab units, no paid service and no local GPU were used.

## Limits, stated plainly

- Three random seeds per comparison. They are enough to show the published gap is not dependable. They are not enough to say whether a small true effect exists in either direction. The 140-bar result is the case in point: 5 wins in 6 runs happen by chance about one time in nine.
- The no-text model had to be rebuilt from a disabled code path, because the authors released only the with-text model.
- What the authors actually ran for the paper is not known. Their code history points to shuffling, and nothing rules out longer training. One question to the authors (how many passes, shuffle on or off, which seed) would settle it. Nothing was sent to them.
