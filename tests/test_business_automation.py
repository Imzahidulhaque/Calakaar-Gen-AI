import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP_FILE = Path(__file__).resolve().parents[1] / "app.py"


class BusinessAutomationTests(unittest.TestCase):
    def open_page(self):
        app = AppTest.from_file(str(APP_FILE), default_timeout=20).run()
        app.switch_page("app_pages/business_automation.py").run()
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
            any(button.key == "generate_workflow_design" for button in app.button)
        )

    def test_design_generation_requires_consent_and_excludes_local_fields(self):
        with (
            patch(
                "utils.config.get_setting",
                side_effect=lambda name, default="": (
                    "test-key" if name == "GEMINI_API_KEY" else default
                ),
            ),
            patch(
                "services.gemini.generate_workflow_design",
                return_value="## Workflow outline\nReview a weekly summary.",
            ) as generate,
        ):
            app = self.open_page()
            app.text_input(key="workflow_name").set_value("Forecast review").run()
            app.text_input(key="workflow_owner").set_value("A private owner").run()

            self.assertTrue(app.button(key="generate_workflow_design").disabled)
            generate.assert_not_called()
            app.checkbox(key="workflow_gemini_consent").check().run()
            app.button(key="generate_workflow_design").click().run()

        self.assertFalse(app.exception)
        generate.assert_called_once_with(
            "test-key",
            trigger="Every week",
            action="Generate a summary",
            threshold=None,
            model="gemini-helium",
        )
        self.assertTrue(
            any("Review a weekly summary." in item.value for item in app.markdown)
        )
        self.assertTrue(app.warning)


if __name__ == "__main__":
    unittest.main()
