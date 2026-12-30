# my-academic-slides · 我的学术汇报

面向中文学术会议、医学研究和组会的 Agent Skill。提供从研究资料整理、PPTX 制作到批注修订和投影验收的工作流程。内置「交大蓝绿」风格，可以继续添加个人模板或单独收藏一种图表布局。

[查看技能指令](SKILL.md) · [下载可编辑版式样稿](assets/sjtu-blue/layouts.pptx) · [查看配色与版式](references/styles/sjtu-blue/style.md) · [扩展风格库](references/extend.md)

## 可以用它做什么

- **新建汇报**　根据听众和时长安排叙事，每页突出一项发现。默认输出可编辑的 PPTX，不生成 PDF。
- **修订现有 PPT**　按批注定位页面，保留手工调整、母版、原图和备注。只改文字时不自动换风格。
- **核对科研结果**　区分总体和有效样本，核对量表、分母和文献阈值。把来源标到对应数据旁，把方法与原文位置放进讲者备注。
- **保存设计偏好**　显式要求保存时再扩展风格库，单次改稿不会改变默认风格。

## 快速安装

这个仓库本身就是一个技能目录。请保留完整目录结构，包括样稿、脚本和样式文件。以下命令使用 Git 和 [GitHub CLI](https://cli.github.com/)，可在 PowerShell、Bash 或 zsh 中执行。

### 1. 确认访问权限

私有仓库需要有读取权限的 GitHub 账号。在实际运行 Agent 的机器上执行以下命令。已登录正确账号时可以跳过登录。

```sh
gh auth status
gh auth login --hostname github.com --git-protocol https --web
gh repo view chtomey/my-academic-slides
```

如果在 Windows 上使用 Codex，在远程 Ubuntu 上使用 agy，两台机器需要分别安装。浏览器已登录不代表远程终端也已授权。

### 2. 选择一个安装位置

**多 Agent 共用**　Codex、Antigravity、Gemini CLI、GitHub Copilot CLI 和 OpenCode 支持个人共享目录。以下命令安装一份，后续只需更新一次。

```sh
gh repo clone chtomey/my-academic-slides "$HOME/.agents/skills/my-academic-slides"
```

**仅 Claude Code**　可单独装到个人技能目录。若希望与上面的共享目录共用同一份文件，改用下文的链接方式。

```sh
gh repo clone chtomey/my-academic-slides "$HOME/.claude/skills/my-academic-slides"
```

**其他安装位置**　按需将命令中的目标路径换成下表中的目录，再追加 `/my-academic-slides`。表中 `~` 表示用户主目录，项目路径相对于项目根目录。每个 Agent 选一种方式即可。

| Agent 与官方说明 | 个人目录 | 项目目录 | 调用或检查 |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills` | `.agents/skills` | 输入 `$my-academic-slides` 后跟要求 |
| [Antigravity / agy](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills` | `.agents/skills` | 在 agy 交互界面输入 `/my-academic-slides` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills` | `.claude/skills` | 输入 `/my-academic-slides` 后跟要求 |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) | `~/.gemini/skills` | `.gemini/skills` | 用 `/skills list` 检查，再用自然语言请求 |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `~/.copilot/skills` | `.github/skills` | 在任务中指明技能名 |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills` | `.opencode/skills` | 要求加载 `my-academic-slides` |

仅在一个项目中使用时，也可以下载 GitHub ZIP，将解压后的目录重命名为 `my-academic-slides`，再放入对应项目目录。确保下一层直接是 `SKILL.md`。在团队项目中先检查版本控制范围，避免把私人模板一并提交。

### 3. 让 Claude Code 共用已安装的技能

已按共享目录安装且 Claude Code 目标目录尚不存在时，选择对应系统的命令。已有本地副本请先保留自己的修改。

**macOS / Linux**

```sh
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/.agents/skills/my-academic-slides" "$HOME/.claude/skills/my-academic-slides"
```

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.claude/skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME/.claude/skills/my-academic-slides" -Target "$HOME/.agents/skills/my-academic-slides"
```

## 验证与使用

重开 Agent 会话，要求它列出可用风格、默认输出格式和样稿路径。当前默认风格为 **交大蓝绿**。本仓库提供指令和资源，实际生成、编辑与预览幻灯片需要 Agent 所在环境具备相应工具。上表的路径与命令按各 Agent 文档整理，尚未逐一在所有客户端实测。

可在技能根目录运行以下命令。列出风格只需要 Python 3。提取 PPTX 样式还需在当前 Python 环境安装 `python-pptx`。部分系统的 Python 命令为 `python3`。

```sh
cd "$HOME/.agents/skills/my-academic-slides"
python scripts/profile.py --list
python -m pip install python-pptx
python scripts/profile.py assets/sjtu-blue/layouts.pptx
```

最后一条命令读取随附的 3 页样稿，输出画布尺寸、常用色值、字体和字号。它只统计文件中显式声明的样式，母版继承效果仍需查看实际页面。

### 可直接使用的提示词

**准备一场会议报告**

> 请使用 my-academic-slides，基于我提供的论文与统计表，为临床医生准备 20 分钟汇报。沿用交大蓝绿风格，每页突出一个发现。给出可编辑 PPTX，文献和讲述要点放入备注。

**按批注修订**

> 使用 my-academic-slides，以我刚上传的版本为准。只改第 4、7 页，保留原始森林图，统一两张表的人群顺序，并核对每项比例的分母。

**扩展模板库**

> 使用 my-academic-slides，把这个新模板保存为「白底期刊风」。保留交大蓝绿作为默认风格，并用同一组示例内容展示两种版式的差异。

## 风格与资源

交大蓝绿采用 16∶9 白底、微软雅黑、深蓝标题和翡翠绿重点行。默认不带具体单位标识。新风格可在 [风格目录](references/styles/) 下独立保存。

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 通用流程、风格选择与交付检查 |
| [style.md](references/styles/sjtu-blue/style.md) | 页面布局、图表、引用与总结页规范 |
| [tokens.json](references/styles/sjtu-blue/tokens.json) | 色值、字号、坐标和间距 |
| [layouts.pptx](assets/sjtu-blue/layouts.pptx) | 研究基础、研究现状、跨研究对照三个可编辑示例 |
| [profile.py](scripts/profile.py) | 枚举风格和提取已有 PPTX 的样式统计 |
| [extend.md](references/extend.md) | 新增整套模板或单个版式的步骤 |

## 更新与常见问题

在实际克隆的目录中执行更新。若有本地样式改动，先备份或提交到自己的分支。ZIP 安装请下载新版本并手动合并个人样式。

```sh
git -C "$HOME/.agents/skills/my-academic-slides" status --short
git -C "$HOME/.agents/skills/my-academic-slides" pull --ff-only
```

- **仓库显示 404**　使用 `gh auth status` 检查账号，并确认该账号可读取此私有仓库。
- **技能没有出现**　检查是否多套了一层目录，确认 Agent 运行在安装所在的机器和用户环境，再重开会话。旧版 Codex 环境也可能已有 `~/.codex/skills/my-academic-slides`，请避免重复安装。
- **其他 Agent 不支持自动发现**　将仓库克隆到该 Agent 可读取的位置，明确要求它先读根目录的 `SKILL.md`，按相对路径读取对应资源。此方式需要 Agent 支持本地文件读取。
- **字形或图表错位**　检查目标电脑的字体和放映软件。用目标设备预览密集表格、图标和页脚，确保没有换行或遮挡。
