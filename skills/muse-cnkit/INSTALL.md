# muse-cnkit 安装与迁移说明

## 是什么

免费、免登录读取国内内容平台的 Agent Skill：微信公众号、B站、微博、
今日头条、抖音（委托 douyin-dl）可读正文；小红书/知乎脚本通道在海外
未登录出口被平台挡（知乎有活浏览器备用，见下），失败如实报告不冒充。
单文件 Python、标准库零依赖，无需 API Key、无需账号。

## 安装

1. 解压 ZIP，把 `muse-cnkit/` 目录放到宿主 Agent 的 skills 目录
   （任意位置均可，脚本不依赖固定路径）。
2. 要求 Python 3.9+。无第三方依赖，不需要建 venv、不需要 pip install。
3. 在宿主的 Skill 注册/路由规则中加入：国内平台链接或分享文案
   （mp.weixin.qq.com、xiaohongshu.com/xhslink.com/xhslink.cn、
   zhihu.com、weibo.com、bilibili.com/b23.tv、douyin.com、toutiao.com）
   → 本 Skill；X/Twitter → 宿主原有工具，不要混用。
4. 运行自检（见下）。

缓存与匿名游客标识（B站 buvid、微博访客 Cookie）运行时自动生成在
`~/.cache/muse-cnkit/`（可用环境变量 `CNKIT_CACHE_DIR` 改位置），
不随包迁移；包内不含任何 Cookie、登录态、缓存或凭据。

## 可选依赖：douyin-dl（仅抖音通道需要）

抖音读取委托开源工具 [lyf9528/douyin-dl](https://github.com/lyf9528/douyin-dl)
（免登录、仅依赖 httpx、输出 JSON）。不装它，其余平台不受影响，
抖音 read 会如实报 `douyin-dl not installed`。

安装方式（装到持久目录，不要装系统盘）：

```bash
git clone https://github.com/lyf9528/douyin-dl.git ~/tools/douyin-dl
cd ~/tools/douyin-dl
python3 -m venv .venv && .venv/bin/pip install httpx
# 入口放到 PATH，或用环境变量指定：
export CNKIT_DOUYIN_DL=~/tools/douyin-dl/.venv/bin/douyin-dl   # 按其 README 的入口调整
douyin-dl info "https://v.douyin.com/vQ4YSK4vAXw/" --pretty    # 能解析出标题/画质即成功
```

cnkit 查找顺序：`CNKIT_DOUYIN_DL` 环境变量 → PATH 中的 `douyin-dl` →
`~/.local/bin/douyin-dl`。
注意：若环境变量 `NO_PROXY` 含 `::1`，httpx 可能报 Invalid port，
把 NO_PROXY 收窄为 `localhost,127.0.0.1` 再运行。

## 知乎活浏览器备用通道（宿主能力要求）

知乎对海外未登录出口的脚本请求返回 403/安全验证，cnkit 脚本读不到正文，
会以 `status=failed` 如实报告并提示 fallback。备用通道不在脚本内，
需要宿主 Agent 具备**活浏览器**能力：

- 能打开任意 URL 的真实浏览器（云浏览器或用户设备浏览器均可），
  未登录状态即可，不需要也不应登录用户账号；
- 能关闭页面上的登录弹窗（最多试 3 次，关不掉就如实报告部分结果）；
- 能读取渲染后页面文本，返回标题/作者/发布时间/正文。

路由规则：cnkit 对知乎报 failed 时，宿主改用活浏览器只读打开原链接；
2026-12-15 实测未登录可读专栏全文。宿主没有活浏览器时，
就如实告诉用户读不到，不要用搜索摘要冒充正文。
小红书活浏览器同被平台 300031 挡，无此备用通道。

## 自检与回归测试

```bash
cd <skill-dir>
python3 scripts/cnkit.py capabilities          # 功能矩阵
python3 scripts/cnkit.py doctor                # 通道探针（微信探针约20s属正常）
bash scripts/selftest.sh                       # 一键回归（联网，约1分钟）
```

selftest 覆盖：capabilities、doctor、B站/头条/微博/抖音 read、
B站/微博 comments、B站 search、知乎/小红书如实失败。
微信 read 因海外限速约 24s/篇，默认不在 selftest 内，
需要时手动跑：`python3 scripts/cnkit.py read "https://mp.weixin.qq.com/s/VOkoUsBaten0YSoY_uTVXg"`。

预期结果（海外出口）：B站/头条/微博/抖音 full，知乎/小红书 failed
并给出明确原因——这就是正确行为，不是故障。国内/住宅出口下
小红书、知乎脚本通道可能直接变 full。

## 卸载

删 skill 目录与 `~/.cache/muse-cnkit/` 即可，不改系统任何配置。

## 文档

- `SKILL.md`：路由规则与平台通道事实（给 Agent 读）
- `../../docs/cnkit-construction-report.md`（集合仓库中）：施工报告（候选实测、去留、成功率）
- `../../docs/cnkit-test-data.json`（集合仓库中）：结构化测试数据（已脱敏，无 Cookie/凭据）
