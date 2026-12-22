import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP_FILE = Path(__file__).resolve().parents[1] / "app.py"


class ResearchStrategyTests(unittest.TestCase):
    def open_page(self):
        app = AppTest.from_file(str(APP_FILE), default_timeout=20).run()
        app.switch_page("app_pages/research_strategy.py").run()
        return app

    def test_missing_key_shows_setup_instructions(self):
        with patch(
            "utils.config.get_setting",
            side_effect=lambda name, default="": (
                "" if name == "GEMINI_API_KEY" else default
            ),
        ):
            app = self.open_page()

        self.assertFalse(app.exception)
        self.assertTrue(
            any("GEMINI_API_KEY" in message.value for message in app.info)
        )
        self.assertFalse(
            any(button.key == "generate_strategy_brief" for button in app.button)
        )

    def test_generation_requires_consent_and_uses_aggregates(self):
        with (
            patch(
                "utils.config.get_setting",
                side_effect=lambda name, default="": (
                    "test-key" if name == "GEMINI_API_KEY" else default
                ),
            ),
            patch(
                "services.gemini.generate_strategy_brief",
                return_value="## Evidence\nA hypothesis to validate.",
            ) as generate,
        ):
            app = self.open_page()
            self.assertTrue(app.button(key="generate_strategy_brief").disabled)
            generate.assert_not_called()

            app.checkbox(key="strategy_gemini_consent").check().run()
            app.button(key="generate_strategy_brief").click().run()

        self.assertFalse(app.exception)
        generate.assert_called_once()
        args, kwargs = generate.call_args
        self.assertEqual(args, ("test-key",))
        self.assertEqual(
            kwargs["question"],
            "Which product or category should we investigate to grow sales?",
        )
        self.assertEqual(
            set(kwargs),
            {
                "question",
                "measure",
                "total",
                "row_count",
                "date_range",
                "category",
                "top_categories",
                "model",
            },
        )
        self.assertGreater(kwargs["row_count"], 0)
        self.assertLessEqual(len(kwargs["top_categories"]), 3)
        self.assertTrue(
            all(
                set(group) == {"category", "value"}
                for group in kwargs["top_categories"]
            )
        )
        self.assertTrue(
            any("A hypothesis to validate." in item.value for item in app.markdown)
        )


if __name__ == "__main__":
    unittest.main()
