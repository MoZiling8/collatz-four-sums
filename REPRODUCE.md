# Reproducing the proof · 复算指南

[English](README.md) · [中文首页](README.zh-CN.md) · [Proof guide](docs/review.md)

Use a clean checkout or unzip the [release archive](https://github.com/MoZiling8/collatz-four-sums/releases/tag/v1.0.0). Open a terminal at the root containing this file. The proof programs use the standard library of Python 3.10 or later, with no downloads, randomness or private input. Allow a few minutes for the search. Run it before building the paper.

请解压完整发行包，在本文件所在目录运行下列命令。仅需 Python 3.10 或更高版本，标准库即可。建议先检查再编译论文。主搜索可能需要几分钟。

```sh
python -I -B -S -X utf8 checks/reproduce.py
```

The last line should read `PASS. Both transcripts match.` The command runs three scripts and compares the two computation logs line by line. A failed bound, unexpected search result, file discrepancy or output mismatch stops the run.

程序按顺序执行下列三个脚本，将两项计算的输出逐行比对。出现界限验证失败、额外文件、校验值变化或日志不符时会中止。也可以逐一运行。

```sh
python -I -B -S -X utf8 checks/integrity.py
python -I -B -S -X utf8 checks/verify.py
python -I -B -S -X utf8 checks/audit.py
```

| Program / 程序 | Role / 用途 | Expected output / 核对 |
|---|---|---|
| [integrity.py](checks/integrity.py) | Compare exact files, except Git metadata and the manifest itself. 核对文件集合与内容。 | [SHA256SUMS.txt](SHA256SUMS.txt) |
| [verify.py](checks/verify.py) | Essential exhaustive search plus a control on small integers. 主证明的穷尽计算，另含小起点对照。 | [results.txt](checks/results.txt) |
| [audit.py](checks/audit.py) | Cross-check input bounds, short words, terminal fractions, ratio rows and filter coverage. 补充核对关键步骤。 | [audit-results.txt](checks/audit-results.txt) |

## Reading the log · 怎样读日志

The path starts with the rightmost coefficient and two zeros. Each further triple records the signed coefficient after normalization of the preceding suffix, the gap and the number of steps of type B in that gap. If the current suffix is negative, the search reverses the signs and swaps the budgets. This convention matters when reading a path. The five paths describe necessary conditions on a relation. None passes equation (12).

日志路径从最右系数及两个零开始，随后是按当前符号约定接入的系数、间距和间距内 B 步数。后缀值为负时会整体变号并交换余量。不要直接把各行路径中的系数串当成固定符号的等式。五条路径都无法通过公式 (12) 的检验。

## File integrity and typesetting · 校验与排版

Compare the ZIP and PDF with [the external checksum file](https://github.com/MoZiling8/collatz-four-sums/releases/download/v1.0.0/SHA256SUMS-release.txt). The manifest inside the ZIP checks internal consistency. GitHub's automatic source archives have their own packaging and may have different ZIP digests.

Copy the entire `paper/` folder elsewhere. In that copy run `tectonic --untrusted four-sums.tex`. Alternatively run pdfLaTeX, BibTeX, then pdfLaTeX twice on `four-sums`. A TeX installation may download missing packages. Timestamps and fonts can change the PDF bytes.

请把 `paper/` 复制到其他目录后编译，避免产生影响包内校验的临时文件。论文参考文献在 [paper/references.bib](paper/references.bib)。根目录的 [references.bib](references.bib) 供读者引用论文与程序包。
