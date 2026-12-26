# 一类受限 Collatz 谷值轨道的四项和唯一性

[中文完整证明](paper/zh-CN.md) · [英文论文](paper/four-sums.pdf) · [下载 PDF](https://github.com/MoZiling8/collatz-four-sums/releases/download/v1.0.0/four-sums.pdf) · [首发版本包](https://github.com/MoZiling8/collatz-four-sums/releases/tag/v1.0.0) · [English](README.md)

**匿名预印本 1.0.0 · 计算机辅助证明 · 未经独立同行评审**

只知道一个和，能否反推出选了几项、每项选了几次？对下面两种转移构成的同一条正整数轨道，每边至多取四个正项时，答案是肯定的。

$$
A(u)=\frac{9u}{8}\quad (u\equiv 0\pmod 8),\qquad
B(u)=\frac{27u-1}{16}\quad (u\equiv 3\pmod {16}).
$$

## 结论与边界

**定理 1**　任意一条合法轨道的值与零组成 $`B_4`$ 集。每次允许重复选项，忽略排列。两侧正项数不同也可以先补零，再应用四项和唯一性。

阶数四对加零后的规范化轨道是最优的。合法一步 $`B(3)=5`$ 给出

$$
3+3+3+3+3=5+5+5+0+0.
$$

这个例子没有判定两边各取五个正项的情形。变换 $`w=36u-5`$ 把两种转移对应到奇数 Collatz 映射中除二次数为 $`(1,2)`$ 和 $`(1,1,2)`$ 的两种记录。可纳入的谷值范围见推论 2。本文没有解决一般的 3N+1 猜想。

## 如何核验

在干净副本的根目录用 Python 3.10 或更新版本运行

```sh
python -I -B -S -X utf8 checks/reproduce.py
```

程序先检查包内文件，再运行[主搜索](checks/verify.py)和[补充核验](checks/audit.py)，逐行对照[搜索日志](checks/results.txt)与[核验日志](checks/audit-results.txt)。仅用标准库，无需联网。

全称证明依赖对带符号加法关系的有限归约和穷尽。程序按访问次数检查 50,369,439 个候选比值，最后的五个分支由公式 (12) 排除。对 65,536 个小起点的直接枚举仅作对照。

## 人机分工与引用

研究发起人选定方向、持续提出问题并安排核验。OpenAI Codex 承担了主要数学工作，包括形成命题、构造证明、编写及运行核验程序，还负责检索文献和撰写中英文稿。详见[人机分工](docs/provenance.md)及正文第 4.2 节。

引用数学结论请使用英文预印本，引用复算结果时请同时列出程序包。欢迎提交具体证明问题、可重复的反例或涵盖此结果的既有文献。

[复核提纲](docs/review.md) · [复算指南](REPRODUCE.md) · [LaTeX 源码](paper/four-sums.tex) · [CFF](CITATION.cff) · [BibTeX](references.bib) · [文件校验清单](SHA256SUMS.txt)
