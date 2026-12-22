import unittest
from unittest.mock import patch

from google.genai import errors

from services.gemini import (
    GeminiServiceError,
    explain_calculation,
    generate_campaign_brief,
    generate_strategy_brief,
    generate_workflow_design,
)


class ExplainCalculationTests(unittest.TestCase):
    def setUp(self):
        self.calculation = {
            "category": "product",
            "measure": "revenue",
            "leader": "Software",
            "leader_value": 8400.0,
            "total": 16100.0,
            "row_count": 12,
            "period": "2025-01-05 to 2025-06-26",
            "top_categories": [{"category": "Software", "value": 8400.0}],
        }

    @patch("services.gemini.genai.Client")
    def test_sends_only_aggregated_facts_and_returns_model_text(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = (
            "Software leads recorded revenue in this dataset."
        )

        explanation = explain_calculation(
            "test-key",
            "Why does Software lead?",
            self.calculation,
        )

        self.assertEqual(
            explanation,
            "Software leads recorded revenue in this dataset.",
        )
        client_class.assert_called_once_with(api_key="test-key")
        request = client.interactions.create.call_args.kwargs
        self.assertEqual(request["model"], "gemini-helium")
        self.assertFalse(request["store"])
        self.assertIn("Software", request["input"])
        self.assertIn("Why does Software lead?", request["input"])
        self.assertNotIn("customer_id", request["input"])

    @patch("services.gemini.genai.Client")
    def test_surfaces_provider_api_errors(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.side_effect = errors.APIError(
            429,
            {"message": "Rate limit exceeded"},
        )

        with self.assertRaisesRegex(
            GeminiServiceError,
            r"request failed \(429\): Rate limit exceeded",
        ):
            explain_calculation(
                "test-key",
                "Why does Software lead?",
                self.calculation,
            )

    @patch("services.gemini.genai.Client")
    def test_rejects_empty_model_output(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = "  "

        with self.assertRaisesRegex(GeminiServiceError, "empty explanation"):
            explain_calculation(
                "test-key",
                "Why does Software lead?",
                self.calculation,
            )

    @patch("services.gemini.genai.Client")
    def test_rejects_missing_api_key_before_request(self, client_class):
        with self.assertRaisesRegex(GeminiServiceError, "GEMINI_API_KEY"):
            explain_calculation(
                "",
                "Why does Software lead?",
                self.calculation,
            )
        client_class.assert_not_called()


class GenerateCampaignBriefTests(unittest.TestCase):
    def setUp(self):
        self.inputs = {
            "brand": "CALAKAAR",
            "audience": "Growing businesses",
            "goal": "Generate demand",
            "channels": ["LinkedIn", "Email"],
        }

    @patch("services.gemini.genai.Client")
    def test_sends_only_consented_campaign_inputs(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = (
            "## Campaign idea\nA practical launch for growing businesses."
        )

        brief = generate_campaign_brief("test-key", **self.inputs)

        self.assertIn("Campaign idea", brief)
        client_class.assert_called_once_with(api_key="test-key")
        request = client.interactions.create.call_args.kwargs
        self.assertEqual(request["model"], "gemini-helium")
        self.assertFalse(request["store"])
        self.assertEqual(
            request["generation_config"],
            {"max_output_tokens": 450},
        )
        self.assertIn("CALAKAAR", request["input"])
        self.assertIn("Growing businesses", request["input"])
        self.assertIn("LinkedIn", request["input"])
        self.assertNotIn("customer_id", request["input"])

    @patch("services.gemini.genai.Client")
    def test_rejects_unsupported_channel_before_request(self, client_class):
        inputs = {**self.inputs, "channels": ["SMS"]}

        with self.assertRaisesRegex(GeminiServiceError, "supported campaign channels"):
            generate_campaign_brief("test-key", **inputs)

        client_class.assert_not_called()

    @patch("services.gemini.genai.Client")
    def test_allows_no_selected_channels(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = "Brief"

        generate_campaign_brief(
            "test-key",
            **{**self.inputs, "channels": []},
        )

        request = client.interactions.create.call_args.kwargs
        self.assertIn('"channels": []', request["input"])
        self.assertIn("keep channel guidance generic", request["input"])


class GenerateStrategyBriefTests(unittest.TestCase):
    def setUp(self):
        self.evidence = {
            "question": "Which category should we investigate?",
            "measure": "Sales",
            "total": 1250.0,
            "row_count": 24,
            "date_range": "2025-01-01 to 2025-06-30",
            "category": "Product category",
            "top_categories": [
                {"category": "Software", "value": 700.0},
                {"category": "Services", "value": 400.0},
            ],
        }

    @patch("services.gemini.genai.Client")
    def test_sends_only_aggregate_evidence_and_returns_strategy(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = (
            "## Evidence\nSoftware recorded 700 in sales."
        )

        brief = generate_strategy_brief("test-key", **self.evidence)

        self.assertIn("Software recorded 700", brief)
        request = client.interactions.create.call_args.kwargs
        self.assertEqual(request["model"], "gemini-helium")
        self.assertFalse(request["store"])
        self.assertEqual(
            request["generation_config"],
            {"max_output_tokens": 500},
        )
        self.assertIn("Which category should we investigate?", request["input"])
        self.assertIn("1250.0", request["input"])
        self.assertIn("700.0", request["input"])
        self.assertIn("not web research", request["input"])
        self.assertNotIn("customer_email", request["input"])

    @patch("services.gemini.genai.Client")
    def test_rejects_too_many_category_totals_before_request(self, client_class):
        evidence = {
            **self.evidence,
            "top_categories": [
                {"category": str(index), "value": float(index)}
                for index in range(4)
            ],
        }

        with self.assertRaisesRegex(GeminiServiceError, "no more than 3"):
            generate_strategy_brief("test-key", **evidence)

        client_class.assert_not_called()


class GenerateWorkflowDesignTests(unittest.TestCase):
    @patch("services.gemini.genai.Client")
    def test_sends_only_supported_workflow_options(self, client_class):
        client = client_class.return_value.__enter__.return_value
        client.interactions.create.return_value.output_text = (
            "## Workflow outline\nReview a weekly summary before sharing."
        )

        design = generate_workflow_design(
            "test-key",
            trigger="Every week",
            action="Generate a summary",
            threshold=None,
        )

        self.assertIn("Review a weekly summary", design)
        request = client.interactions.create.call_args.kwargs
        self.assertEqual(request["model"], "gemini-helium")
        self.assertFalse(request["store"])
        self.assertEqual(
            request["generation_config"],
            {"max_output_tokens": 500},
        )
        self.assertIn('"trigger": "Every week"', request["input"])
        self.assertIn('"action": "Generate a summary"', request["input"])
        self.assertNotIn("owner", request["input"])
        self.assertNotIn("source", request["input"])

    @patch("services.gemini.genai.Client")
    def test_requires_a_valid_threshold_for_threshold_trigger(self, client_class):
        with self.assertRaisesRegex(GeminiServiceError, "threshold is required"):
            generate_workflow_design(
                "test-key",
                trigger="Metric threshold reached",
                action="Generate a summary",
                threshold=None,
            )

        client_class.assert_not_called()


if __name__ == "__main__":
    unittest.main()
