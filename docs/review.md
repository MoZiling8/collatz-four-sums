# A guide to auditing the computation · 复核提纲

[English paper](../paper/four-sums.pdf) · [中文证明](../paper/zh-CN.md) · [How to run](../REPRODUCE.md)

The main logical step is to show that any genuine collision generates a path to a recorded node. The program may retain spurious paths. The last inequality must exclude every one it retains as a possible stop.

| Location | What the argument needs | Implementation |
|---|---|---|
| Section 1 | Work on one legal trajectory. The five-term counterexample needs zero. The translation to valleys uses the number of positive terms modulo 36. | `direct` in [verify.py](../checks/verify.py) and the valuation check in [audit.py](../checks/audit.py) |
| Equations (3)–(4) | The inverse errors are nonnegative. The error between two weighted sums is bounded by four times the maximum error. | Exact terminal fractions in both programs |
| Equations (5)–(9) | Each nonempty gap contributes a numerator divisible by nine. The first coefficient of each suffix survives modulo nine. This bounds every next gap. | `visit` tests the dyadic numerator and the strict inequality (11) before every extension |
| Section 3.1 | A zero representative means the first positive start is the modulus. For spans above 16 the cutoff weakens the test. | `minima_by_lifting` and a separate whole-word congruence calculation |
| Equations (8) and (10) | The left endpoint is rounded up and the right down. The interval is closed. The bound is checked again at the new span. | `interval_table`, `bisect_left` and `bisect_right` in [verify.py](../checks/verify.py) |
| Sections 3.3–3.4 | Zero bins cover unused terms and very distant terms. Both signs and repeated units are permitted. Recording a stop must not suppress further extensions. | `make_filter` builds a set and a bit array. `screen` in [audit.py](../checks/audit.py) checks all 1,407,003 unordered bin pairs including repetitions. |
| Equation (12) | Compare each of five stops with the error for its actual span. | [Search paths](../checks/results.txt) and [supplementary results](../checks/audit-results.txt) |

## 复核时容易混淆的量

- 50,369,439 是所有区间里按访问次数计的比值条目数，同一表行可被不同节点访问。程序还单独检查了 65,536 个小起点。
- 16 是最小起点表的计算深度，200 是间距表容量。前者通过单调性给出保守界，后者依靠逐节点检验的公式 (11)。两者均未限制真实轨道的长度。
- 可结束节点不等于合法轨道。最后一关用精确误差界排除五个可结束节点。补充程序还对跨度一至三的全部记录直接比较各个下标多重集合。
- 补充程序的最小起点检查合成整条记录后再求解，筛选表检查会读取主程序生成的实际数组。两套程序均由同一 AI 工具编写，没有外部同行评审或证明助理核验。

For a possible counterexample, give the initial positive integer, the legal steps and the two index multisets. For an implementation issue, identify a specific comparison and the state at which it fails.
