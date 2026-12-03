# Autograms: sentences that count their own letters

Every sentence below is verified by counting the characters of the rendered text.

**Letters only (found in 8 seconds):**

> This sentence contains three a's, one b, three c's, two d's, thirty-three e's, seven f's, one g, six h's, ten i's, one j, one k, one l, one m, twenty-four n's, sixteen o's, one p, one q, nine r's, twenty-six s's, seventeen t's, five u's, five v's, four w's, four x's, four y's and one z.

**Letters plus its own commas, apostrophes and hyphens (found in 116 s):**

> This sentence contains five a's, one b, four c's, two d's, forty-one e's, six f's, two g's, thirteen h's, thirteen i's, one j, one k, two l's, three m's, twenty-seven n's, nineteen o's, four p's, one q, twelve r's, thirty-three s's, thirty t's, three u's, seven v's, nine w's, two x's, eight y's, one z, twenty-seven commas, twenty-one apostrophes and five hyphens.

**A different opening:**

> This autogram contains five a's, one b, two c's, two d's, thirty-one e's, five f's, five g's, eight h's, twelve i's, one j, one k, two l's, two m's, eighteen n's, sixteen o's, one p, one q, six r's, twenty-seven s's, twenty-one t's, three u's, seven v's, eight w's, three x's, four y's and one z.

**The three autograms for "This sentence contains"**, with how often the search landed on each (out of 152 hits in the long run):

- (74×) This sentence contains three a's, one b, three c's, two d's, thirty-five e's, six f's, two g's, seven h's, eleven i's, one j, one k, two l's, one m, twenty-two n's, fifteen o's, one p, one q, five r's, twenty-six s's, twenty-one t's, one u, seven v's, eight w's, three x's, five y's and one z.
- (48×) This sentence contains three a's, one b, three c's, two d's, thirty-one e's, five f's, two g's, six h's, eleven i's, one j, one k, two l's, one m, twenty-one n's, sixteen o's, one p, one q, five r's, twenty-seven s's, twenty t's, two u's, six v's, eight w's, four x's, five y's and one z.
- (30×) This sentence contains three a's, one b, three c's, two d's, thirty-three e's, seven f's, one g, six h's, ten i's, one j, one k, one l, one m, twenty-four n's, sixteen o's, one p, one q, nine r's, twenty-six s's, seventeen t's, five u's, five v's, four w's, four x's, four y's and one z.

**Signed ones.** "Claude found that this sentence contains" has (at least) four autograms, and "This sentence was found by
Claude and contains" has two. "A machine counted this sentence and found" gave none in 10 CPU-minutes. Two of them:

> Claude found that this sentence contains five a's, one b, four c's, four d's, thirty-seven e's, ten f's, three g's, eight h's, eleven i's, one j, one k, three l's, one m, twenty-four n's, fifteen o's, one p, one q, seven r's, twenty-seven s's, twenty-one t's, six u's, eight v's, five w's, two x's, five y's and one z.

> This sentence was found by Claude and contains six a's, two b's, four c's, five d's, thirty-one e's, seven f's, two g's, six h's, fourteen i's, one j, one k, two l's, one m, twenty-two n's, sixteen o's, one p, one q, six r's, thirty-three s's, eighteen t's, five u's, seven v's, seven w's, six x's, five y's and one z.

(All six are in `signed.txt`. Each one was re-checked by a separate parser that reads the number words back and recounts.)

A hypothesis I haven't tested: if the counting map behaves roughly like a random map, each stated count has about a
1-in-σ chance of matching its true count, and the search box holds about Π(range/σ) points. That puts the expected
number of fixed points per opening around one. Openings would then have small Poisson-like numbers of autograms
(0, 1, 2, 3, 4…, as observed), and many would have none at all.

*A rough check* (`poisson_check.sh`, `poisson_results.txt`): 24 openings of the form "This ___ contains" (line, list,
caption, tally, …), 2.5 CPU-minutes each. The number of distinct autograms found was 0 for 9 openings, 1 for 11, 2 for 2
and 3 for 2: mean 0.88, variance 0.78. A Poisson distribution with that mean predicts 10.0 / 8.8 / 3.8 / 1.1 openings. That's
consistent with the guess, but the detection is incomplete (many solutions were hit only once, so others were surely
missed), so it isn't a confirmation.

## What I found out

- **Easier than its reputation.** The search (`search.py`) is a fixed-point iteration: claim some counts,
  count the resulting sentence, then move a random subset of claims to their true values, and restart if it wanders.
  For "This sentence contains" it finds an autogram in seconds.
- **But there are very few of them.** Across 56 CPU-minutes (`collect.py`, eight seeds), there were 210 hits and only
  **3 distinct** autograms for that prefix, the same three in every run, found 100, 71 and 39 times. They seem to have basins of
  attraction of different sizes. This is a random search, so it can't prove there are only three, but nothing new
  turned up after the first few minutes. An exact count looks out of reach: ten letters (a b c d j k m p q z) never
  occur in number words, so their counts are fixed, but the other 16 interact.
- **The wording matters enormously.** In two minutes each: "This autogram contains" gave 1 solution;
  "This sentence has", "Here is a sentence with" and a ladder-themed prefix gave none. The ladder prefix
  ("A word ladder from corn to coin needs one step, and this sentence contains") also got 20 CPU-minutes with
  nothing.
- **Cleverer wasn't better.** Simulated annealing on the total counting error (`anneal.py`) found one autogram
  in 12 CPU-minutes, against roughly 8 seconds for the plain iteration. Jumping straight to the true count
  seems to be the right move. Smoothing that out with annealing just slows it down.

Format conventions: "and" before the last item, "x's" for plurals and no apostrophe for a count of one,
hyphenated numbers ("twenty-four"), and case-insensitive counting.
