# AI Creative Lab

AI Creative Lab 是一个无需 API key 的本地多 Agent 项目生成助手。它可以把项目名称、简介、目标用户和技术关键词整理成适合 GitHub README、课程作业或比赛成果提交的结构化说明。

## 项目解决的核心痛点

- 很多项目已经有代码或想法，但缺少清晰的核心痛点、目标用户和成果表达。
- README、申报材料和展示文案经常需要反复改写，耗时且标准不稳定。
- 普通模板只能生成静态内容，无法展示 Agent 拆解、推理、改写和评审的过程。

## 核心逻辑流

1. 用户输入项目名称、项目简介、目标用户和技术关键词。
2. 创意 Agent 提炼项目定位、核心痛点和功能亮点。
3. 编码 Agent 生成模块结构、核心流程和伪代码。
4. 编辑 Agent 将中间结果整理成 GitHub README 风格的正式草稿。
5. 评审 Agent 按完整性、清晰度、Agent 特征和可展示性评分，并给出优化建议。

## 多 Agent 协作

项目采用本地规则和模板模拟多 Agent 协作，不调用外部模型，也不依赖网络。虽然它不是在线大模型应用，但保留了 Agent 工作流的关键边界：理解需求、拆解问题、规划结构、生成文案、质量评审。

## 功能特性

- 本地运行：只依赖 Flask，不需要 API key。
- Web 界面：首屏就是项目生成工具，适合现场演示。
- 过程可见：页面会展示每个 Agent 的中间输出。
- GitHub 友好：输出内容包含核心痛点、核心逻辑流、多 Agent 协作和 README 草稿。
- 可测试：内置标准库 `unittest` 测试，不额外增加测试依赖。

## 项目结构

```text
ai-creative-lab/
├── agents/
│   ├── creative_agent.py
│   ├── coder_agent.py
│   ├── editor_agent.py
│   └── critic_agent.py
├── examples/
│   └── sample_output.md
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── main.py
├── requirements.txt
└── README.md
```

## 快速开始

### 环境要求

- Python 3.10 或更高版本

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动项目

```bash
python main.py
```

启动后访问：

```text
http://127.0.0.1:5000
```

## API 示例

```bash
curl -X POST http://127.0.0.1:5000/create ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"AI 简历优化助手\",\"description\":\"帮助求职者把零散经历整理成更适合岗位投递的简历内容。\",\"audience\":\"应届生和转行求职者\",\"keywords\":\"Flask, 多 Agent, README\"}"
```

接口会返回：

- `final_result`：完整项目说明和 README 草稿。
- `score`：评审 Agent 给出的分数。
- `feedback`：评审 Agent 的优化建议。
- `steps`：每个 Agent 的中间输出。

## 运行测试

```bash
python -m unittest tests.test_app
```

## 示例输出

查看 [examples/sample_output.md](./examples/sample_output.md)。

## 适用场景

- GitHub 项目上传前的 README 草稿生成。
- 课程作业、竞赛项目或实验成果的材料整理。
- 多 Agent 工作流的本地演示。
- AI 项目原型的快速包装和展示。
