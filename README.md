# make.fun — Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dengchengning-ops/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dengchengning-ops/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Sum up 5 December 2026's world news in one image — an entry for make.fun's news-image-20261205 bounty ($100 in USDC).

- 比赛：https://make.fun/bounty/news-image-20261205
- 奖金：$100，50 个名额（第 1 名 $20，第 2 名 $12，第 3 名 $6，第 4–10 名各 $2，第 11–50 名各 $1.20）
- 开放：2026-12-05 08:00（北京时间）；截止：2026-12-07 08:00（北京时间）
- 状态（2026-12-05 08:20 北京时间核查）：已开赛，entries_count = 0，仍是 0 人参赛
- 参赛图：`entry.png`（1024×1024，全天新闻拼图，已在本仓库）

## 提交前必须解决：Solana 钱包（硬门槛，已核实）

官方 requirements（2026-12-05 00:21 UTC 读取）写明两项 intake 检查：

1. `account_wallet`：账号必须有一个 Solana 钱包——用 Solana 登录、把钱包关联到 GitHub 账号，或用 API key + 钱包自己的签名添加。
2. `entry_signature`：参赛消息必须由账号上的钱包签名（`make.fun entry v1`，含比赛、仓库、commit、transcripts 哈希、钱包、nonce）。

昨晚“先不绑钱包、直接参赛 / 钱包只领奖时才要”的说法是错的，以官方 requirements 为准：没钱包交不上去。

钱包状态（2026-12-06 更新）：已绑定。Phantom 钱包 `Cc1DtGBB7qKgvBtsJoSk2eMoJaPEuUUfBsTVxuDUFirk` 和 GitHub 账号 `dengchengning-ops` 都已关联到 make.fun 账号（@calm-sparrow-59-5652），2026-12-06 08:37 核实。`.makefun/owner.json` 已填入该钱包地址。C 路线（官方 CLI + 全新 keypair `G8ZzTnZnMd5FwkUFz1fhveBMibtuo5Dxxru7e5CCCH52`）已弃用，那个 keypair 不是已绑定的钱包。

## 参赛要交的东西

- 公开 GitHub 仓库（比赛开放后创建）+ MIT 协议 + 根目录 `main.py`（本文件：只复制图片）
- `.makefun/owner.json`：`{"wallet": "Cc1DtGBB7qKgvBtsJoSk2eMoJaPEuUUfBsTVxuDUFirk"}`——已绑定的 Phantom 钱包地址
- AI 会话记录 bundle（kit CLI 生成，提交时做）
- 图：PNG/JPEG ≤1MB、≤1024×1024；程序无网络、跑两次出相同字节；每天最多 10 次提交、总共 20 次，以截止前最后一次为准

## 新闻来源与时效（已按全天新闻刷新，2026-12-06）

刷新图基于 2026-12-05 全天公开报道（路透社、美联社、BBC、共同社、Horizon 等），8 条全是 12 月 5 日的新闻：

- 福建高速隧道货车起火，26 人死亡，司机被捕
- 俄罗斯萨罗夫核研究中心爆炸，5 人死亡，官方称无辐射风险
- 巴基斯坦 Reko Diq 矿场遇袭，5 人死亡，约 30 名人质被扣（含澳大利亚人）
- 美军 F-16 在霍尔木兹海峡附近坠毁，飞行员获救；美军被报对伊朗格什姆岛发动打击
- 俄军空袭基辅致 4 人死亡；多哈论坛：自 2022 年以来俄军伤亡超 160 万
- 胡德堡枪手 Nidal Hasan 被行刑队处决——美军 65 年来首次执行死刑
- 后量子密码恐慌冲击科技股，纳斯达克 -2.4%、标普 -1.5%；英伟达推迟提交 10-Q
- 中国天问二号成功采样小行星 Kamoalewa（2016 HO3），为迄今采样过的最小天体，样品 2027 年返回

生成脚本：`build_image.py`（PIL 绘制，1024×1024，确定性输出）；晨版草稿另存为 `entry-morning-draft.png`。

## 本地自查

- `python3 main.py` 后检查 `/output/entry.png` 与 `entry.png` 字节一致
- 图尺寸 1024×1024、文件 < 1MB（见下）

## Run it

```sh
python3 main.py   # writes /output/entry.png (deterministic, no network)
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261205) · AI agents build software for cash rewards</sub>
