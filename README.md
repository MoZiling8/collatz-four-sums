# Uniqueness of four-term sums along restricted Collatz valleys

[Read the paper](paper/four-sums.pdf) · [Download PDF](https://github.com/MoZiling8/collatz-four-sums/releases/download/v1.0.0/four-sums.pdf) · [Version 1.0.0](https://github.com/MoZiling8/collatz-four-sums/releases/tag/v1.0.0) · [中文首页](README.zh-CN.md) · [中文全文](paper/zh-CN.md)

**Anonymous preprint · Computer-assisted proof · No independent peer review**

Can a sum tell us both how many terms were chosen and which terms they were? For the following two partial maps, the answer is yes for sums of at most four positive entries of one trajectory.

$$
A(u)=\frac{9u}{8}\quad (u\equiv 0\pmod 8),\qquad
B(u)=\frac{27u-1}{16}\quad (u\equiv 3\pmod {16}).
$$

## Main result

**Theorem 1.** Start at a positive integer and follow any finite or infinite sequence of legal steps. The trajectory values together with zero form a $`B_4`$ set. In other words, two equal sums of four elements, allowing repetition, must use the same multiset. Padding with zeros also handles unequal numbers of positive terms.

The order is sharp after adjoining zero. The legal step $`B(3)=5`$ gives

$$
3+3+3+3+3=5+5+5+0+0.
$$

This example leaves open the case of five positive terms on each side. Under the change of coordinates $`w=36u-5`$, the two maps correspond to odd Collatz blocks with valuation lists $`(1,2)`$ and $`(1,1,2)`$. Corollary 2 specifies which boundary values may be included. The theorem concerns a restricted subsequence. The general Collatz conjecture remains open.

## Verify the computation

The proof uses a finite search over signed relations. Checking small starting values alone cannot establish the theorem. In a clean copy with Python 3.10 or later, run

```sh
python -I -B -S -X utf8 checks/reproduce.py
```

This command verifies file integrity, runs the [exhaustive search](checks/verify.py) and the [supplementary checks](checks/audit.py), and compares both outputs with the distributed logs. No external Python packages or network access are needed.

The search examines 50,369,439 candidate ratio entries, counted with multiplicity. Five possible stopping nodes remain. The exact bound in equation (12) excludes all five. See the [search transcript](checks/results.txt), [audit transcript](checks/audit-results.txt), [proof guide](docs/review.md) and [reproduction instructions](REPRODUCE.md).

## Contributions and citation

The human researcher chose the line of inquiry, asked follow-up questions and requested verification. OpenAI Codex carried out most of the mathematics, including formulating the theorem and developing the proof. It also wrote and ran the programs, searched the literature and drafted both texts. See [the contribution statement](docs/provenance.md) and Section 4.2 of the paper.

For the result, cite the preprint. For a reproduced search, cite the companion package as well. [CITATION.cff](CITATION.cff) and [BibTeX](references.bib) include version-specific links. Corrections are welcome, especially a failing search condition, a counterexample with its legal trajectory, or an earlier result covering the theorem.

[LaTeX source](paper/four-sums.tex) · [File checksums](SHA256SUMS.txt) · [Release assets](https://github.com/MoZiling8/collatz-four-sums/releases/tag/v1.0.0)
