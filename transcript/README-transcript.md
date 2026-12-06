# make.fun 投稿 transcript（松散文件）

比赛：https://make.fun/bounty/news-image-20261205
截止：2026-12-07 08:00 北京时间

## 文件

| 文件 | 内容 | 行数 | 大小 |
|---|---|---|---|
| `session-main.jsonl` | 主会话：从老大注册成功那句（2026-12-05 23:58:29Z）起，到提交检查单发出的那条（2026-12-06 01:21:53Z）止 | 443 | 约 1.5 MB |
| `session-image-refresh.jsonl` | 子会话：按全天新闻刷新 entry.png 那次（2026-12-06 00:08–00:13 UTC） | 299 | 约 0.9 MB |
| `makefun-run.json` | 运行记录：任务、规则、声明（仓库/钱包/截止）和上面两个文件的 sha256 | — | — |

## 处理说明

- 主会话原文件从 2026-12-04 开始，只截了参赛相关的 443 行；之后无关的聊天（Kaggle、微信桥等）没放进来。
- 会话里老大贴过的 Kaggle 令牌已打码为 `[REDACTED-KAGGLE-TOKEN]`（共 15 处），那是凭证、不是参赛内容，绝不能原样交出去。
- 短板：松散文件里没有 usage 用量记录（用量在本地数据库里，只有官方 CLI 的 `--muse-usage` 能取到）。官方 CLI 打包是更稳的路，但两次被系统安全检查拦住，没下载成套件。

## 提交前还差两步

1. 推 README：已推（2026-12-06 11:26，commit `3f9985eb`），提交时用这个新 SHA，**不要用 fea725a**。
2. 仓库 About 在 GitHub App 里填（Description / Website / Topics 见检查单）。
