import json
import os
import tempfile
import unittest
from pathlib import Path

from workbench.checkpoint import write_checkpoint
from workbench.classify import classify
from workbench.router import route
from workbench.verify import verify_python_tree


class CoreTests(unittest.TestCase):
    def test_classification_and_security_guard(self):
        task = classify("perform a security vulnerability review")
        self.assertEqual(task.domain, "cybersecurity")
        self.assertIn("scope-guard", task.capabilities)

    def test_router_is_unverified_without_runtime_configuration(self):
        previous = os.environ.pop("WORKBENCH_MODELS", None)
        try:
            self.assertFalse(route(classify("write code")).verified)
        finally:
            if previous is not None:
                os.environ["WORKBENCH_MODELS"] = previous

    def test_router_uses_declared_runtime_model(self):
        previous = os.environ.get("WORKBENCH_MODELS")
        os.environ["WORKBENCH_MODELS"] = json.dumps({"local": ["test-model"]})
        try:
            selected = route(classify("write code"))
            self.assertEqual((selected.provider, selected.model), ("local", "test-model"))
            self.assertTrue(selected.verified)
        finally:
            if previous is None:
                os.environ.pop("WORKBENCH_MODELS", None)
            else:
                os.environ["WORKBENCH_MODELS"] = previous

    def test_checkpoint_and_python_verifier(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example.py").write_text("value = 1\n", encoding="utf-8")
            self.assertTrue(all(result.passed for result in verify_python_tree(root)))
            checkpoint = write_checkpoint(root, "test", "passed", "continue")
            self.assertTrue(checkpoint.exists())


if __name__ == "__main__":
    unittest.main()
