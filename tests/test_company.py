import os
from pathlib import Path
import runpy
import shutil
import sqlite3
import sys
import tempfile
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, call, patch


ROOT = Path(__file__).resolve().parents[1]
DEPARTMENTS = ("daniel", "ethan", "marcus", "olivia", "sophia", "alex", "emma")
EXPECTED_AGENTS = ("arthur", *DEPARTMENTS, "arthur")


class CompanyWorkflowTest(unittest.TestCase):
    def test_cli_runs_eight_agents_with_nine_mock_responses(self):
        goal = "Uji siklus perusahaan tanpa API"
        model = "mock-model"
        outputs = [f"Draf {index} ({name})" for index, name in enumerate(EXPECTED_AGENTS)]
        sdk = ModuleType("openai")
        sdk.OpenAI = Mock()
        create_response = sdk.OpenAI.return_value.responses.create
        create_response.side_effect = [SimpleNamespace(output_text=text) for text in outputs]

        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            script = shutil.copyfile(ROOT / "main.py", workspace / "main.py")
            shutil.copytree(ROOT / "prompts", workspace / "prompts")

            with (
                patch.dict(sys.modules, {"openai": sdk}),
                patch.dict(os.environ, {"OPENAI_MODEL": model}, clear=True),
                patch.object(sys, "argv", [str(script), goal]),
                patch("builtins.print") as log,
            ):
                runpy.run_path(str(script), run_name="__main__")

            sdk.OpenAI.assert_called_once_with()
            self.assertEqual(create_response.call_count, len(EXPECTED_AGENTS))
            for index, (name, request) in enumerate(zip(EXPECTED_AGENTS, create_response.call_args_list)):
                with self.subTest(agent=name, request=index + 1):
                    payload = request.kwargs
                    prompt = (ROOT / "prompts" / f"{name}.txt").read_text()
                    self.assertTrue(prompt.strip())
                    self.assertTrue(payload["instructions"].startswith(prompt + "\n"))
                    self.assertEqual(payload["model"], model)
                    self.assertIn(goal, payload["input"])
                    for previous_output in outputs[:index]:
                        self.assertIn(previous_output, payload["input"])

            with sqlite3.connect(workspace / "company.db") as database:
                reports = database.execute(
                    "SELECT goal, agent, status, report FROM reports ORDER BY id"
                ).fetchall()
            self.assertEqual(
                reports,
                [(goal, name, "draft_ready", text) for name, text in zip(EXPECTED_AGENTS, outputs)],
            )
            self.assertEqual((workspace / "latest_report.md").read_text(), outputs[-1])
            self.assertEqual(log.call_args, call(outputs[-1]))


if __name__ == "__main__":
    unittest.main()
