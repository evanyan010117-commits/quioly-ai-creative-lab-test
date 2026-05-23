import unittest

from main import app


class CreateEndpointTest(unittest.TestCase):
    def test_create_returns_complete_agent_output(self):
        client = app.test_client()

        response = client.post(
            "/create",
            json={
                "name": "AI 简历优化助手",
                "description": "帮助求职者把零散经历整理成更适合岗位投递的简历内容。",
                "audience": "应届生和转行求职者",
                "keywords": "Flask, 多 Agent, README, 本地演示",
            },
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()

        self.assertIn("项目解决的核心痛点", data["final_result"])
        self.assertIn("核心逻辑流", data["final_result"])
        self.assertIn("多 Agent 协作", data["final_result"])
        self.assertIn("README 草稿", data["final_result"])
        self.assertGreaterEqual(data["score"], 80)
        self.assertTrue(data["feedback"])
        self.assertEqual(
            [step["agent"] for step in data["steps"]],
            ["创意 Agent", "编码 Agent", "编辑 Agent", "评审 Agent"],
        )

    def test_create_uses_defaults_for_missing_fields(self):
        client = app.test_client()

        response = client.post("/create", json={})

        self.assertEqual(response.status_code, 200)
        data = response.get_json()

        self.assertIn("AI 项目生成助手", data["final_result"])
        self.assertNotIn("未明确目标用户", data["final_result"])


if __name__ == "__main__":
    unittest.main()
