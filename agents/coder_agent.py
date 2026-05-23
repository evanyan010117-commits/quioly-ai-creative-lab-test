class CoderAgent:
    """生成模块拆分、核心逻辑流和伪代码。"""

    def design(self, project, creative_output):
        return {
            "modules": [
                "输入采集层：接收项目名称、简介、目标用户和技术关键词。",
                "创意分析层：提炼项目定位、核心痛点和功能亮点。",
                "逻辑规划层：生成模块结构、核心流程和 Agent 协作说明。",
                "文案编辑层：整理为 GitHub README 风格的正式草稿。",
                "质量评审层：按完整性、清晰度、Agent 特征和可展示性评分。",
            ],
            "logic_flow": [
                "用户提交项目基础信息。",
                "创意 Agent 分析目标用户和应用场景，输出核心痛点与项目亮点。",
                "编码 Agent 将项目拆成输入、分析、生成、评审四个阶段，并生成核心逻辑流。",
                "编辑 Agent 合并各阶段结果，生成 README 草稿和成果说明。",
                "评审 Agent 检查内容是否覆盖痛点、流程、Agent 协作和展示价值，并返回评分建议。",
            ],
            "pseudo_code": (
                "project = collect_input()\n"
                "idea = creative_agent.generate(project)\n"
                "design = coder_agent.design(project, idea)\n"
                "readme = editor_agent.refine(project, idea, design)\n"
                "score, feedback = critic_agent.evaluate(readme)\n"
                "return readme, score, feedback"
            ),
            "agent_flow": (
                "本项目包含长链推理式的多步骤处理：先理解项目意图，再拆解痛点，"
                "随后规划技术结构，最后进行文案整合和质量评审。虽然本地演示版不调用真实大模型，"
                "但保留了多 Agent 协作的任务边界和信息流。"
            ),
        }
