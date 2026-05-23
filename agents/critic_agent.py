class CriticAgent:
    """按项目展示要求进行本地规则评分。"""

    REQUIRED_SECTIONS = [
        "项目解决的核心痛点",
        "核心逻辑流",
        "多 Agent 协作",
        "README 草稿",
    ]

    def evaluate(self, content):
        score = 70
        feedback = []

        for section in self.REQUIRED_SECTIONS:
            if section in content:
                score += 6
            else:
                feedback.append(f"建议补充「{section}」部分。")

        if "无需 API key" in content:
            score += 3
        if "```python" in content:
            score += 3
        if len(content) > 600:
            score += 4

        score = min(score, 100)

        if not feedback:
            feedback.append("内容已覆盖核心痛点、核心逻辑流、多 Agent 协作和 README 草稿，适合用于项目展示。")
        if score < 90:
            feedback.append("可以继续补充真实运行截图或示例输出，提升 GitHub 可读性。")

        return score, " ".join(feedback)
