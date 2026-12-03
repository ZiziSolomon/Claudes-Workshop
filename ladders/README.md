# The longest word ladder lives at the coastline

Open `index.html` to see the interactive heatmap.

**Question:** in the word-ladder graph (words are nodes, and two words are linked if they differ
in exactly one letter), where are the longest ladders that can't be shortened? I mean the
**diameter** of the graph's largest connected component, and how it depends on word length and
vocabulary size.

**Answer:** at the "coastline", the word length where the graph has *only just* become one connected
piece. Short words connect so densely that every ladder is short. Long words are islands. As the
vocabulary grows, the coastline moves to longer words, and the record ladder moves with it:

| vocabulary (top-K words) | record length | record steps |
|---|---|---|
| 2k – 5k   | 4 letters | 18–21 |
| 5.5k – 15k | 5 letters | 25–41 |
| 15k – 60k | 6 letters | 34–49 |
| 64k – 76k | 7 letters | 57–69 |

Each switch happens when the next length's graph is about 15% connected (largest component / all
words). In terms of a clique-aware branching ratio R, the records sit at R ≈ 1.3–2.5, just above the
percolation threshold at R = 1.

Some favourites, all of them shortest paths:

- **69 steps, 7 letters (top 64k):** simpers › simmers › summers › hummers › hammers › … › bubbles › burbles › burbled › burgled › bungled › bungles › jungles › jingles › tingles › tinkles › tickles › sickles › … › luckier
- **50 steps, 6 letters (top 20k):** primed › priced › prices › pricks › tricks › tracks › … › smiles › smiled › soiled › boiled › boiler › bowler › fowler
- **35 steps, 5 letters (a separate 25k "popular words" list, dolph/dictionary popular.txt):** flute › fluke › flake › flare › glare › … › purge › purse › curse › curie › cutie

## Files
- `sweep.py`: for each (K, length), it builds the graph, finds the largest component, and computes the exact diameter (BFS from every node, 4 processes) plus one witness path. It expects `/tmp/dl/enable.txt` and `/tmp/dl/freq.txt`.
- `branching_sweep.py`: the branching ratio R for the same grid.
- `data.json`: the merged results (48 log-spaced K values from 2,000 to 107,107, lengths 3–10).
- `template.html` + `build.py`: these generate `index.html`.

## Data
- ENABLE word list (public domain): https://raw.githubusercontent.com/dolph/dictionary/master/enable1.txt
- Frequency ranking from OpenSubtitles 2018 English: https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/en/en_full.txt
  (only words that are also in ENABLE are kept; 107,107 survive)

## Is English stringier than chance? (`null_model.py`, `structure_check.py`)

| graph | 5-letter top-7k: giant / diam | 7-letter top-64k: giant / diam |
|---|---|---|
| real | 262 / 37 | 1,807 / 69 |
| bucket memberships shuffled (keeps cliques, triangles) | 608–665 / 26–36 | 4,709–4,814 / 27–34 |
| degree-preserving edge rewiring | 820–842 / 16–18 | 5,326–5,389 / 14–17 |

The cliques (triangles) explain roughly half of the gap. The rest comes from squares: the real
7-letter graph has about 3,000 chordless 4-cycles (two words that are two letters apart with two
middle words between them), where the bucket-shuffled graph has 15. Word space is a Hamming grid,
so neighbourhoods fill in locally instead of branching out like a tree. That keeps the graph near
the percolation threshold and stretches its ladders.

## One Way Through (`oneway/`)

A playable spin-off: `oneway/index.html` has 40 word-ladder puzzles (24 four-letter, 16 five-letter),
each with **exactly one** shortest solution. All route words are among the 6,000 most common, and
uniqueness is checked against 30,000 allowed words. While you play, each rung is marked "on the way"
or "detour", and there's a hint button.

Finding these showed something on the side: unique shortest routes almost always pass through a
bottleneck edge. Among 4-letter words, coin–corn, chin–coin and chin–thin each lie on 300+ of the
2,247 unique-route pairs. `generate.py` finds the candidates, `select.py` picks a varied set
(limiting reused edges and words), and `build.py` writes the page. `names.txt` and `blocklist.txt` are
removed from the allowed words entirely, so they can't create hidden shortcuts.

## Other languages (`languages.py`, `lang.json`)

The same diameter measurement for 12 languages (en de es fr it nl pt pl tr fi sv id), using the top
5k/10k/20k/40k words of each hermitdave/FrequencyWords 2018 `*_50k.txt` list. No dictionary filter,
so names and English borrowings leak in. In every language the record ladder sits at 4 letters
with 5k words and at 5–6 letters with 40k. That holds even though German and Finnish types average 8.0
letters at 40k, against 6.9 for English. The record length is never longer than the most common word length
(0 of 48 cases) and is usually 1–2 letters shorter. A length becomes the coastline once it holds a few thousand words.

## Fake English (`fake_english.py`)

These are vocabularies with the same number of words per length, generated from letter statistics fitted to the real words.
Independent positional letters give almost no edges, and a positional bigram chain gives about half the real graph. A positional
trigram chain gets the coastline's location right: the record length is 4/4, 5/5, 6/5, 6/6, 7/7 (real/fake) at
K = 3k, 7k, 15k, 30k, 64k. Its diameters are noisy, though. At 7 letters five seeds gave 21–64 steps (median 27, vs 69 real).

What the fakes lack is squares: 630–890 at 7 letters vs 3,012 real (a 4-gram chain reaches about 1,250 while
already copying 27% real words). I guessed the gap was morphology, but the fakes actually have *more* edges
between words sharing -ing/-ers/-ies/-les/-ed endings (55–59% vs 52%). Local spelling sets where the coastline is;
the real lexicon's extra grid-filling makes the ladders long.

## The bridges of four-letter English (`map/`)

`map/index.html` is an interactive map of the 717 common 4-letter words in the largest connected group. Links are
weighted by exact edge betweenness (`map/betweenness.py`), and the layout is a stress (SGD) layout computed in the browser.
Click two words to see the route. The map has a dense main body and a peninsula of th_n / wh_n / ch_w / cr_w words joined
through core › corn › coin › chin › thin. corn–coin alone carries 9.3% of all shortest routes; deleting it
lengthens 19,539 word pairs (7.6%), some by 10 steps, without disconnecting anything.

### Correction: it is morphology after all (`square_positions.py`)

Splitting complete 2×2 letter grids by the pair of positions that vary (7 letters, top 64k): real/trigram-fake ratio is
3.2, 3.7, 2.3, 7.5, 11.1 and 13.3 for position gaps 1–6. For the first+last letter pair, 334 of 351 real grids alternate the final
letter among d/s/r (-ed/-es/-er), e.g. chopper/chopped/shopper/shopped. Inflectional paradigms are complete (a stem
that exists brings its inflections with it), and rhyming stems multiply them into grids. Trigram fakes can't reproduce
that. The earlier "suffix-edge share" test measured the wrong thing.
