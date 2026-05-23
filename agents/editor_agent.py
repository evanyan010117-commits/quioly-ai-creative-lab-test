class EditorAgent:
    """把 Agent 中间结果整理成 GitHub README 风格文案。"""

    def refine(self, project, creative_output, technical_output):
        pain_points = "\n".join(f"- {item}" for item in creative_output["pain_points"])
        highlights = "\n".join(f"- {item}" for item in creative_output["highlights"])
        modules = "\n".join(f"- {item}" for item in technical_output["modules"])
        logic_flow = "\n".join(
            f"{index}. {item}"
            for index, item in enumerate(technical_output["logic_flow"], start=1)
        )

        return f"""# {project["name"]}

{creative_output["positioning"]}

## 项目解决的核心痛点

{pain_points}

## 功能亮点

{highlights}

## 核心逻辑流

{logic_flow}

## 多 Agent 协作

{technical_output["agent_flow"]}

## 模块结构

{modules}

## 核心伪代码

```python
{technical_output["pseudo_code"]}
```

## README 草稿

本项目适合用于 GitHub 项目展示、课程作业和比赛成果提交。用户只需要输入项目名称、
项目简介、目标用户和技术关键词，系统就会自动生成结构化说明，帮助项目更快完成从想法到展示材料的转化。
"""
