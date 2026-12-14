import json
import unittest
from unittest.mock import patch
from io import BytesIO
import triage


class TriageTests(unittest.TestCase):
    def test_baseline(self):
        report = triage.evaluate(triage.baseline)
        self.assertEqual((report["correct"], report["missed_pages"], report["false_pages"]),
                         (8, 1, 1))

    def test_invalid_output_counts_as_miss(self):
        report = triage.evaluate(lambda _: "PAGE please", [("failure", "PAGE")])
        self.assertEqual((report["invalid"], report["missed_pages"]), (1, 1))

    def test_perfect(self):
        self.assertEqual(triage.evaluate(lambda _: "LOG", [("resolved", "LOG")])["correct"], 1)

    @patch.dict("os.environ", AZURE_OPENAI_ENDPOINT="https://demo.openai.azure.com",
                AZURE_OPENAI_DEPLOYMENT="demo", AZURE_OPENAI_API_KEY="dummy")
    @patch("urllib.request.urlopen")
    def test_azure_request(self, send):
        send.return_value = BytesIO(b'{"choices":[{"message":{"content":" PAGE "}}]}')
        self.assertEqual(triage.azure("sample"), "PAGE")
        request = send.call_args.args[0]
        self.assertEqual(json.loads(request.data)["messages"][-1]["content"], "sample")
        self.assertTrue(request.full_url.endswith("/openai/v1/chat/completions"))
