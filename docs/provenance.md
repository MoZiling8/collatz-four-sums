# Contributions and version history · 人机分工与版本

[English paper](../paper/four-sums.pdf) · [中文全文](../paper/zh-CN.md) · [Release](https://github.com/MoZiling8/collatz-four-sums/releases/tag/v1.0.0)

## Human and AI contributions

The human researcher chose the Collatz problem and pursued questions about additive relations between successive valleys, including how congruences constrain weighted sums. The researcher requested proof checks, a search for related work and reproducible code. The researcher reports doing some derivations on paper during the wider investigation. No specific step of this theorem can be reliably attributed to that work. The human researcher has not independently checked the entire proof.

OpenAI Codex carried out most of the mathematical work. It formulated the precise statement, developed the backward error estimate and finite search, wrote and ran the verification programs, searched the literature and drafted the texts. Codex (GPT-6) prepared the English manuscript, the accompanying Chinese exposition and the release materials. The cross-checks use alternative calculations for specific steps and share some code with the search. They were carried out by the same AI tool. The manuscript has not undergone independent peer review or proof-assistant verification.

## 研究分工

研究发起人选择 Collatz 问题，围绕相邻谷值之间的加法关系、同余对加权和的限制等方向持续追问，要求核验、查新并提供复算程序。发起人表示在整体研究期间做过纸上推导，目前无法把它们对应到本定理的某个证明步骤。发起人尚未独立复核全部证明。

OpenAI Codex 承担主要数学工作，形成具体命题，推导反向误差界和有限搜索方法，编写并运行程序，查阅文献并撰写稿件。Codex（GPT-6）整理本版英文稿、中文证明与发布材料。交叉检查在部分步骤使用不同的计算方法，也会调用主程序中的部分代码。各项检查由同一 AI 工具完成。尚未经过独立同行评审或证明助理核验。

## Version 1.0.0

This is the first public version of this paper and its companion package. The English text uses the symbol C for a suffix value. The search transcript retains the label `abs(B)` from the earlier computation. The notation for the map B is unchanged. The public paper and citation entries use the byline Anonymous. The repository identifies the publishing account.

The SHA-256 digest of the [distributed PDF](https://github.com/MoZiling8/collatz-four-sums/releases/download/v1.0.0/four-sums.pdf) is

```text
1bc0dc0ae8c474899eb93fb1b6f59a641b4fc04094dbaef66e259bb5a9044608
```

Cite the [paper](../references.bib) for the theorem and the package for reproducible computation. No DOI is claimed. This result concerns the two specified transitions and leaves the general Collatz conjecture open.
