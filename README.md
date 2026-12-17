# Five covering designs, one to five blocks smaller

Author: Ömer Faruk Bayrak (omerfarukbayrak@ofcodedev.me)

A (v,k,t) covering design is a list of k-point blocks on the points 1..v such that every t-point subset lies inside at least one block. C(v,k,t) is the smallest possible number of blocks. The files here give these upper bounds:

| Bound | Best listed before | Listed by | Lower bound | File |
|---|---|---|---|---|
| **C(33,9,3) ≤ 79** | 80 | Flavio Perona, 2008 | 74 | `designs/C_33_9_3_79.txt` |
| **C(39,11,3) ≤ 75** | 77 | Terenzio Lazzarotto, 2014 | 68 | `designs/C_39_11_3_75.txt` |
| **C(41,11,3) ≤ 86** | 87 | Franco Atzeni, 2025 | 79 (see below) | `designs/C_41_11_3_86.txt` |
| **C(56,13,3) ≤ 133** | 136 | Franco Atzeni, 2025 | 117 | `designs/C_56_13_3_133.txt` |
| **C(57,13,3) ≤ 137** | 142 | Franco Atzeni, 2025 | 119 | `designs/C_57_13_3_137.txt` |

"Best listed before" is the size in the La Jolla Coverings Repository (D. M. Gordon), archive version 1.2.1 of 10 November 2026 ([doi:10.5281/zenodo.24119701](https://doi.org/10.5281/zenodo.24119701)). The names and years are those of its entries, and so are the lower bounds, except for C(41,11,3): the archive gives 75, and R. Gardiner proved C(41,11,3) ≥ 79 in *Covering designs: structural proofs and Lean 4 verification*, version 2.0.0, Zenodo, 2026 ([doi:10.5281/zenodo.23699809](https://doi.org/10.5281/zenodo.23699809)).

What else was checked, on 16 and 17 December 2026: a second online table that is still updated showed the same five sizes (80, 77, 87, 136 and 142), and its neighbouring entries do not imply any of the bounds here; 29 public GitHub repositories on covering designs and 295 Zenodo records on covering designs showed nothing smaller, and neither did arXiv and web searches, which so far cover every case here except C(56,13,3). Several older papers could be read only as abstracts, and results that were submitted elsewhere but not yet listed cannot be seen from outside. If you know an earlier or better design, please open an issue so that this page can be corrected.

## Check them

Python 3, no dependencies:

```
python3 verify_cover.py 33 9 3 designs/C_33_9_3_79.txt --max-blocks 79
python3 verify_cover.py 39 11 3 designs/C_39_11_3_75.txt --max-blocks 75
python3 verify_cover.py 41 11 3 designs/C_41_11_3_86.txt --max-blocks 86
python3 verify_cover.py 56 13 3 designs/C_56_13_3_133.txt --max-blocks 133
python3 verify_cover.py 57 13 3 designs/C_57_13_3_137.txt --max-blocks 137
```

Each command walks over every triple of points and prints one JSON line; `"uncovered": 0` and `"ok": true` mean that the design is a covering. Before publication each design was also checked by a second, separately written program.

Files have one block per line, with points numbered from 1. `SHA256SUMS` lists their checksums.

## How they were found

Computer search with the number of blocks fixed below the listed size: simulated annealing over single-point swaps, then a weighted tabu search for the last uncovered triples, starting from random blocks. The runs that produced these files took between 8 seconds and 30 minutes, each on one processor core. The search program, the verifier and this page were written by Claude (Anthropic), an AI model, working for the owner of this repository.

These are upper bounds from a search. Nothing here shows that they are optimal.

## History

- 16 December 2026, 15:49 (UTC+3): first version, with C(39,11,3) ≤ 76 and C(57,13,3) ≤ 141.
- 16 December 2026, evening: C(39,11,3) ≤ 75 and C(57,13,3) ≤ 140.
- 17 December 2026: C(56,13,3) ≤ 133, a new entry, and C(57,13,3) ≤ 137, both from overnight runs.

The earlier files are in the git history.

## Citation

See `CITATION.cff`, or use "Cite this repository" on GitHub.

## License

MIT, see `LICENSE`.
