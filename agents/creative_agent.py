class CreativeAgent:
    """提炼项目价值、核心痛点和展示亮点。"""

    def generate(self, project):
        name = project["name"]
        description = project["description"]
        audience = project["audience"]
        keywords = project["keywords"]

        return {
            "positioning": (
                f"{name} 是一个面向{audience}的本地 AI Agent 演示工具，"
                f"用于把「{description}」这类项目想法整理成可展示、可提交、可上传 GitHub 的项目说明。"
            ),
            "pain_points": [
                "项目代码或想法已经存在，但缺少清晰的痛点、目标用户和成果表达。",
                "README、比赛申报和项目展示材料常常需要反复改写，耗时且标准不稳定。",
                "普通模板只能生成静态文案，无法展示 Agent 拆解、推理、评审和改写的过程。",
            ],
            "highlights": [
                "无需 API key，下载后即可在本地运行和演示。",
                "通过多 Agent 串联展示从想法到 README 草稿的完整链路。",
                f"围绕 {keywords} 等关键词生成更贴合项目语境的说明内容。",
            ],
        }
