# Absorption Ledger — 吸收账本

> 只增不覆盖。每个收编条目记录来源（上游 PR/issue）、去向（落点文件）与状态。
> 快照基准：上游 nvbn/thefuck，2026-11-28，156 open PR / 316 open issues，main @ c7e7e1d。

| 来源 | 主题 | 状态 | 落点 |
| --- | --- | --- | --- |
| #1180 #1247 #1359 #1404 #1465 #1475 #1479 #1483 #1487 #1497 #1499 #1516 #1525 #1534 #1555 #1569 #1580 #1610 #1619（19 PR 兼容簇） | Python 3.12+：distutils.spawn 移除 | ✅ 已吸收（2026-12-01） | thefuck/system/unix.py（shutil.which 替代，逐 PR 署名见注释） |
| #988（yoavtzelnick） | rm / 安全防护：匹配不再依赖报错文本，执行前确认 | ✅ 已吸收（2026-12-01） | thefuck/rules/rm_root.py + tests/rules/test_rm_root.py |
| #1020（brahamdelam） | 自我保护：missing_space 多候选 + uninstall_thefuck 拦截 | ✅ 已吸收（2026-12-01） | thefuck/rules/missing_space_before_subcommand.py、thefuck/rules/uninstall_thefuck.py + 测试 |
| #1639（stphliyz-lgtm） | dirty_unzip/dirty_untar 越目录删除防护（cwd 前缀修正） | ✅ 已吸收（2026-12-01） | thefuck/rules/dirty_unzip.py、thefuck/rules/dirty_untar.py + 回归测试 |

## Publication record (append-only)

- **2026-11-28** — 收编启动（宗源令「开工全流程跑完」）：本地克隆上游快照（main 至 c7e7e1d），数据快照全量落档（156 PR / 316 issues / 168 contributors / 533 致谢人）。分诊矩阵 v1.0 完成（156 PR 全处置：Python 3.12+ 兼容大簇 19 / 新规则 39 / 修复与安全 28 / 依赖翻新簇 27（一人 27 连投近似重复，取最优一套）/ 功能与性能 13 / 文档 13 / 测试与 CI 10 / 重构 7）。致谢名单 533 人（120 PR 作者 + 263 议题发起人 + 150 长期贡献者）。README 复活版（原版存档 docs/README-upstream.md）；NOTICE 按 MIT（Copyright (c) 2015-2022 Vladimir Iakovlev 原样保留）。**候宗源核字定名；公开上站候宗源当次令。**
- **2026-11-28** — 定名核字与上站（宗源核字「**知非**」）：复活仓名定 **Zhifei (知非)**——典出蘧伯玉「行年五十而知四十九年非」，知错而改，即本工具之本义。README / ACKNOWLEDGMENTS / NOTICE 三处落名（commit 06fcf73）。公开仓 **tanbopiao/zhifei** 创建并推送 main（06fcf73），topics 8 枚（cli/command-line/developer-tools/python/revival/community/mit-license/open-source）。上游邀约已发：**nvbn/thefuck#1640**（邀请 156 PR/316 issue 作者携原编号来投，@-提及仅限 isagoakira 27 PR/nkakonas/cjoshmartin/soraxas 四位最高产作者及 #1638 接盘意向人 TriTacLe，其余 533 人以致谢页承载防 spam）。账本同步本条。
- **2026-12-01** — 首批吸收落码（宗源令「首批修复合并后带实据回帖」）：按分诊矩阵优先级落地 22 个 PR——Python 3.12+ 兼容簇 19 PR（distutils.spawn → shutil.which，一处最优实现覆盖全簇，逐 PR 署名入注释）＋安全修复 3 PR（#988 rm / 确认防护、#1020 自我保护双落点、#1639 dirty_unzip/dirty_untar 越目录防护）。全量回归 1887 passed / 16 skipped（tests/，排除 functional）。README 规则清单补 uninstall_thefuck。回应上游 #1640 的共建与发布之问：回帖附本账本与提交链接为凭。
