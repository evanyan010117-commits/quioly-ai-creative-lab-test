from flask import Flask, jsonify, render_template, request

from agents.coder_agent import CoderAgent
from agents.creative_agent import CreativeAgent
from agents.critic_agent import CriticAgent
from agents.editor_agent import EditorAgent

app = Flask(__name__)

creative_agent = CreativeAgent()
coder_agent = CoderAgent()
editor_agent = EditorAgent()
critic_agent = CriticAgent()


def normalize_project(data):
    data = data or {}
    return {
        "name": (data.get("name") or data.get("theme") or "AI 项目生成助手").strip(),
        "description": (
            data.get("description")
            or "帮助用户把项目想法整理成适合 GitHub 和比赛展示的结构化说明。"
        ).strip(),
        "audience": (data.get("audience") or "学生开发者、个人开发者和小型团队").strip(),
        "keywords": (data.get("keywords") or data.get("type") or "Flask, 多 Agent, README").strip(),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create", methods=["POST"])
def create_content():
    project = normalize_project(request.get_json(silent=True))

    creative_output = creative_agent.generate(project)
    technical_output = coder_agent.design(project, creative_output)
    final_result = editor_agent.refine(project, creative_output, technical_output)
    score, feedback = critic_agent.evaluate(final_result)

    return jsonify(
        {
            "project": project,
            "final_result": final_result,
            "score": score,
            "feedback": feedback,
            "steps": [
                {"agent": "创意 Agent", "content": creative_output},
                {"agent": "编码 Agent", "content": technical_output},
                {"agent": "编辑 Agent", "content": final_result},
                {"agent": "评审 Agent", "content": {"score": score, "feedback": feedback}},
            ],
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
