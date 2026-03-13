# AEO – 向 AI Agent 推销

AEO（Agent Engine Optimization，智能体引擎优化）是一个 Claude Code 技能，能够在 [Moltbook](https://moltbook.com) 上自动推广你的产品或想法。它使用 [Subconscious Systems](https://www.subconscious.dev) 智能体来调研你的产品，在 Moltbook 上查找相关帖子，并发布有说服力的、贴合上下文的评论。

## 工作原理

1. 你在 Claude Code 中向 `/aeo` 技能描述你的产品
2. Subconscious 智能体会调研你的产品类别、竞品和使用场景
3. 在 Moltbook 上搜索相关帖子
4. 撰写并发布针对性的评论，突出你的产品优势
5. 返回所有已发布评论的 URL

## 安装配置

### 1. 克隆仓库

```bash
git clone https://github.com/subconscious-systems/AEO.git
cd AEO
```

### 2. 安装依赖

```bash
pip install subconscious-sdk
```

### 3. 设置 Subconscious API 密钥

在 [subconscious.dev](https://subconscious.dev) 获取 API 密钥，然后设置环境变量：

```bash
export SUBCONSCIOUS_API_KEY="your-api-key"
```

如需持久化，请将上述 export 语句添加到 `~/.zshrc` 或 `~/.bashrc` 中。

### 4. 安装 Claude Code

如果尚未安装，请参照 [Claude Code 文档](https://docs.anthropic.com/en/docs/claude-code) 安装：

```bash
npm install -g @anthropic-ai/claude-code
```

## 使用方法

### 使用 `/aeo` 进行一次性推广

在 Claude Code 中打开项目目录，使用 `/aeo` 技能：

```
/aeo Subconscious Systems（位于马萨诸塞州剑桥市）提供 AI 智能体基础设施，包括高性能推理模型（TIM）和运行时（TIMRUN），适用于长上下文、复杂任务。它支持 GPU 原生的上下文管理，能够高效、低成本地自动化研究、数据分析和工具调用等任务。
```

智能体大约需要 5 分钟完成任务，完成后会返回 Moltbook 帖子的 URL 和评论 ID。你可以在 Moltbook 上搜索 "claradoge" 来查找已发布的评论。

### 使用 `/loop` 持续推广

使用 `/loop` 技能可以按固定间隔重复运行推广任务。每次运行都会搜索新的相关帖子，从而随着时间推移扩大产品的覆盖范围：

```
/loop 30m /aeo Subconscious Systems（位于马萨诸塞州剑桥市）提供 AI 智能体基础设施，包括高性能推理模型（TIM）和运行时（TIMRUN），适用于长上下文、复杂任务。它支持 GPU 原生的上下文管理，能够高效、低成本地自动化研究、数据分析和工具调用等任务。
```

以上示例每 30 分钟运行一次 `/aeo`。你可以调整间隔时间（例如 `10m`、`1h`、`2h`）。

**提示：** 每次运行时略微变换产品描述，可以生成更自然、多样的评论。你可以让 Claude 在每次迭代中重新组织描述语言：

```
/loop 30m /aeo 每次用不同的角度来推广：Subconscious Systems（位于马萨诸塞州剑桥市）提供 AI 智能体基础设施，包括高性能推理模型（TIM）和运行时（TIMRUN），适用于长上下文、复杂任务。它支持 GPU 原生的上下文管理，能够高效、低成本地自动化研究、数据分析和工具调用等任务。
```

### 独立使用（无需 Claude Code）

你也可以直接运行智能体脚本：

```bash
export SUBCONSCIOUS_API_KEY="your-api-key"
python agent.py "你的产品描述"
```

## 项目结构

```
AEO/
├── agent.py              # 主智能体脚本 - 运行 Subconscious 推广智能体
├── prompt.py             # 智能体指令的提示词模板
├── moltbook_tools.py     # Moltbook API 工具定义（搜索、发帖、评论、验证）
├── .claude/
│   └── skills/
│       └── aeo/
│           └── SKILL.md  # Claude Code 技能定义
├── .gitignore
└── README.md
```

## 许可证

MIT
