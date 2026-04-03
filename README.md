
<div align="center">

# 赛博葬礼 · Cyber Funeral Skill

> *"人会离开，数据会留下。欢迎参加一场允许版本管理的数字葬礼。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

同事跑了，你蒸馏同事。前任分了，你蒸馏前任。自己还活着，你蒸馏自己。<br>
那如果一个人已经离开了呢？<br>
我们能不能不假装复活他，只是认真把他留下的语气、故事和记忆整理好？<br>

**于是就有了：赛博葬礼。**

<br>

提供逝者的聊天记录、日记、照片、亲友回忆、讣告或生平材料<br>
我们将其整理为一套可运行的纪念结构：<br>
**Part A — Memorial Memory（纪念记忆） + Part B — Voice Persona（语气人格） + Part C — Epitaph / Eulogy（墓志铭与悼词）**<br>
生成一个可保存、可追忆、可对话的数字纪念体。

[安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [English](README_EN.md)

</div>

---

## 安装

### Claude Code

> **重要**：Claude Code 从 **git 仓库根目录** 的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/cyber-funeral-skill .claude/skills/create-cyber-funeral

# 或安装到全局（所有项目都能用）
git clone https://github.com/YOUR_USERNAME/cyber-funeral-skill ~/.claude/skills/create-cyber-funeral
```

### 依赖（可选）

```bash
pip install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-cyber-funeral
```

按提示输入逝者姓名、关系、基础信息、人物印象，然后选择数据来源。所有字段均可跳过，只有口述材料也能生成纪念体。

完成后用 `/{slug}` 调用该纪念 Skill，进入纪念对话模式。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-memorials` | 列出所有赛博葬礼纪念体 |
| `/{slug}` | 调用完整纪念体 |
| `/{slug}-memory` | 纪念档案模式（查看生平、关系、时间线） |
| `/{slug}-voice` | 语气人格模式（只保留表达风格） |
| `/{slug}-epitaph` | 输出墓志铭 / 纪念短文 / 悼词 |
| `/cyber-funeral-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-memorial {slug}` | 删除 |

---

## 效果示例

> 输入：`爷爷，退伍军人，安徽人，嘴硬心软，不爱说大道理，但总会把事先做了`。

**场景一：纪念对话**

```
用户      ❯ 我最近过得不太好

赛博葬礼 ❯ 先把饭吃了。

             你每次一难受就先把作息弄乱，脑子里转八百圈，事一件没落地。
             我要是还在，大概也不会先跟你讲什么大道理。
             先去吃点热的，睡一觉，明天该办的事一件件办。

             难受可以，别把自己拖垮。
```

**场景二：墓志铭生成**

```
用户      ❯ 给他写一句墓志铭

赛博葬礼 ❯ 他不擅长说爱，却把责任活成了本能。
```

**场景三：人生时间线**

```
用户      ❯ 帮我整理他的人生时间线

赛博葬礼 ❯ 1952 年出生于安徽 rural 家庭
             1971 年参军
             1980 年退伍返乡进入单位工作
             1984 年成家
             1990—2008 年承担家庭主要经济责任
             2024 年离世
```

---

## 功能特性

### 数据源

| 来源 | 格式 | 备注 |
|------|------|------|
| 微信聊天记录 | WeChatMsg / 留痕 / PyWxDump 导出 | 推荐，重点提取逝者原话 |
| QQ 聊天记录 | txt / mht 导出 | 适合早年材料 |
| 社交媒体 / 日记 | 截图 / Markdown / TXT | 提取价值观和表达风格 |
| 照片 | JPEG/PNG（含 EXIF） | 提取时间线和地点 |
| 口述 / 访谈 / 讣告 | 纯文本 | 用于补全生平与他人印象 |

### 生成的 Skill 结构

每个纪念体由三部分组成：

| 部分 | 内容 |
|------|------|
| **Part A — Memorial Memory** | 生平经历、重要事件、家庭关系、习惯偏好、他人印象、成长轨迹 |
| **Part B — Voice Persona** | 5 层表达结构：硬规则 → 身份 → 说话风格 → 情感模式 → 人际行为 |
| **Part C — Epitaph / Eulogy** | 一句话墓志铭、碑文版、家属纪念版、追悼会悼词 |

运行逻辑：`收到消息 → Voice Persona 判断逝者会怎么回应 → Memorial Memory 补充生平背景 → Epitaph/Eulogy 模块在需要时生成纪念文本`

### 支持的标签

**人物标签**：嘴硬心软 · 外冷内热 · 不善表达 · 节俭 · 重责任 · 好面子 · 倔强 · 慢热 · 爱操心 · 讲义气 · 温和 · 暴脾气 · 沉默寡言 · 幽默 · 仪式感强

**关系标签**：顾家 · 严父型 · 陪伴型 · 刀子嘴豆腐心 · 老派浪漫 · 行动派关心 · 不爱麻烦别人 · 不喜欢诉苦

**补充标签**：可兼容 MBTI、星座、职业身份等标签，但仅作辅助，不覆盖真实材料。

### 进化机制

* **追加记忆** → 找到更多聊天记录/日记/照片/口述 → 自动分析增量 → merge 进对应部分
* **对话纠正** → 说「这不像他会说的话」→ 写入 Correction 层，立即生效
* **版本管理** → 每次更新自动存档，支持回滚

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准：

```text
create-cyber-funeral/
├── SKILL.md                  # skill 入口（官方 frontmatter）
├── prompts/                  # Prompt 模板
│   ├── intake.md             #   对话式信息录入
│   ├── self_analyzer.md      #   纪念记忆提取
│   ├── persona_analyzer.md   #   语气人格提取（含标签翻译表）
│   ├── self_builder.md       #   memorial.md 生成模板
│   ├── persona_builder.md    #   persona.md 五层结构模板
│   ├── merger.md             #   增量 merge 逻辑
│   └── correction_handler.md #   对话纠正处理
├── tools/                    # Python 工具
│   ├── wechat_parser.py      # 微信聊天记录解析
│   ├── qq_parser.py          # QQ 聊天记录解析
│   ├── social_parser.py      # 社交媒体内容解析
│   ├── photo_analyzer.py     # 照片元信息分析
│   ├── skill_writer.py       # Skill 文件管理
│   └── version_manager.py    # 版本存档与回滚
├── selves/                   # 生成的纪念体 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

* **原材料质量决定还原度**：聊天记录 + 日记/照片 + 亲友回忆 > 只有模糊印象
* 建议优先提供：
  1. **日常闲聊** — 最能提炼语气和口头禅
  2. **重要节点材料** — 入伍、工作、成家、搬迁、病中、离别等
  3. **情绪波动的记录** — 生气、安慰、担心、开心时的表达
  4. **他人评价** — 有助于还原别人眼中的他
* 这是一个帮助整理和纪念的工具，不是宣称“通灵”或“复活”
* 逝者不会被还原成 100% 真实的人，这个 Skill 只代表基于现有材料的一次数字纪念版本

---

### 推荐的聊天记录导出工具

以下工具为独立的开源项目，本项目不包含它们的代码，仅在解析器中适配了它们的导出格式：

- **[WeChatMsg](https://github.com/LC044/WeChatMsg)** — 微信聊天记录导出（Windows）
- **[PyWxDump](https://github.com/xaoyaoo/PyWxDump)** — 微信数据库解密导出（Windows）
- **留痕** — 微信聊天记录导出（macOS）

## 致谢 & 引用

本项目架构灵感来源于：
- **[同事.skill](https://github.com/titanwings/colleague-skill)**（by titanwings）— 首创“把人蒸馏成 AI Skill”的双层架构
- **[前任.skill](https://github.com/therealXiaomanChu/ex-partner-skill)**（by therealXiaomanChu）— 将双层架构迁移到亲密关系场景
- **[自己.skill](https://github.com/notdog1998/yourself-skill)**（by notdog1998）— 将视角转向“自我蒸馏”，完善了自我记忆与人格模板

**赛博葬礼** 在这些创意之上继续往前走：对象不再是同事、前任或自己，而是已经离开的人。它不主张“复活”，只想认真完成一次数字纪念。

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准，兼容 Claude Code 和 OpenClaw。
同时感谢GPT5.4、Claude Code、VScode对本项目的大力支持。

---

### 写在最后

> “葬礼的另一面，是留下来的人还想继续说话。”

这个 Skill 不会让谁回来。它只是把散落在聊天记录、照片、笔记和回忆里的东西，整理成一个还能被调用的版本。

你可以把它当作纪念馆、电子墓碑、家庭档案，或者一场带点黑色幽默的数字葬礼。

**人会离开，数据会留下。**

**欢迎参加数字永生。**

MIT License © [RunqingZhang](https://github.com/Zhrq-vis)
