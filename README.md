# Six covering designs on 31 to 49 points

These six block lists give upper bounds on **C(v,k,t)**, the least number of
k-element blocks on v points needed to contain every t-element subset.
An exhaustive local check found **zero uncovered subsets** among 53,261,343
subsets across the six designs.

| Certificate | Upper bound | Repository | Fewer blocks | Subsets checked |
|:--|--:|--:|--:|--:|
| [31.16.7.txt](31.16.7.txt) | 655 | 765 | 110 | 2,629,575 |
| [33.17.7.txt](33.17.7.txt) | 657 | 757 | 100 | 4,272,048 |
| [46.24.6.txt](46.24.6.txt) | 163 | 171 | 8 | 9,366,819 |
| [47.24.6.txt](47.24.6.txt) | 173 | 201 | 28 | 10,737,573 |
| [48.25.6.txt](48.25.6.txt) | 166 | 171 | 5 | 12,271,512 |
| [49.25.6.txt](49.25.6.txt) | 172 | 200 | 28 | 13,983,816 |

The comparison uses the [Covering Repository](https://coveringrepository.com/download.aspx)
[three-parameter archive](https://coveringrepository.com/download_archive_vkt.aspx)
downloaded on 17 December 2026 (UTC+8). Its SHA-256 was
`ce0009d1097e53fb9506ff9bc57a7cb970f8ddb4c4297e5757c594d10b00b0c6`.
The six rows occur on lines 5126, 5605, 8964, 8965, 9457 and 9458, counting
blank lines. The table compares block counts with that snapshot only.
No claim of optimality, priority or external certification is made.

## Verify the certificates

Keep the six text files and [verify.py](verify.py) in one directory. Use
Python 3.10 or later. The script needs only the standard library and runs offline.

```sh
python verify.py
```

The final line should read

```text
PASS  6 designs  1,986 blocks  53,261,343 subsets  0 uncovered
```

Each `v.k.t.txt` is an ASCII file without a header. Each line contains one
block of k distinct integers from 1 through v, separated by spaces. Preserve
LF line endings for the byte-level SHA-256 check. If Git converts line endings
on checkout, use the original files from the repository ZIP.

The verifier compares each file with the digest and block count in the script,
checks the labels and rejects duplicate blocks. It builds a bit set of incident
blocks for each point, then enumerates all increasing t-tuples. A nonempty
intersection of their bit sets identifies at least one block containing the
tuple. The script also checks the number of tuples against the binomial
coefficient and exits with an error on any failed check.

## How the blocks were constructed

### Seven-subsets on 31 and 33 points

Both designs start from the 685-block covering of seven-subsets on 32 points
by 113121101 in [C-189](https://cairn-commons.com/claims/C-189). It revises
the affine templates in [C-187](https://cairn-commons.com/claims/C-187)
by 113121101, which builds on [C-178](https://cairn-commons.com/claims/C-178)
by kyle.

- **31 points.** Delete point 17 from each block containing it. This frees one
  position in each affected block. To remove a block, fill vacant positions in
  other blocks to recover every seven-subset that would lose its last covering
  block. After 30 removals, fill the remaining vacancies and renumber the points.
- **33 points.** Add point 33 to every block. When removing a block, replace 33
  in selected surviving blocks with old points to restore coverage on the
  original 32 points. Require the blocks still containing 33 to cover every
  six-subset of the old points. This allows 28 removals.

### Six-subsets on 46 to 49 points

These four designs adapt the three-group construction and the 19-block
cover on 32 points in [C-141](https://cairn-commons.com/claims/C-141)
by ben. Each uses 120 core blocks and three smaller covers on pairs of groups.

| v | Group sizes A, B, D | A ∪ B | A ∪ D | B ∪ D | Total blocks |
|--:|:--|--:|--:|--:|--:|
| 46 | 14, 16, 16 | 12 | 12 | 19 | 163 |
| 47 | 15, 16, 16 | 17 | 17 | 19 | 173 |
| 48 | 17, 16, 15 | 18 | 16 | 12 | 166 |
| 49 | 17, 16, 16 | 18 | 18 | 16 | 172 |

For 46 and 47 points, assign consecutive labels to A, B and D in order.
For 48 and 49 points, assign 1–16 to A, 17–32 to B and 33 through v−1 to D.
The special point v belongs to A and appears in every core block.

Within each group, label the ordinary points by distinct four-bit vectors
starting at zero. Choose one common nonzero normal a and an independent bit
b for each group. Take all ordinary points x with a · x = b modulo two in
their group. Include the special point if present and fill to k points.
This gives 15 × 8 = 120 choices.

For any six-subset meeting all three groups, choose a representative in
each group containing an ordinary point of the subset. Differences from
these representatives impose at most three linear constraints on a. Even
when the special point is the only member in A, five ordinary points in two
groups give just three constraints. A nonzero normal exists in four dimensions.
Choose the bits to include the representatives, and the whole subset is covered.

Every remaining six-subset lies in a pair of groups. The table gives the
numbers of supplementary blocks for these unions. The local upper bounds
are also recorded in the [La Jolla Covering Repository, version 1.2.1](https://doi.org/10.5281/zenodo.24119701).
For example, the 31-point union B ∪ D in the 48-point design uses a
12-block cover on 30 points with one new point added to each 24-point block.

## Attribution and licenses

The Cairn Commons constructions credited above are used under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The six adapted
block lists and this README are available under the same license. When
redistributing them, retain the credits and source links and describe any
further changes. The [verification script](verify.py) is available under the
MIT License included in its header.

OpenAI Codex assisted with construction searches, verification code,
exhaustive checks and documentation.
