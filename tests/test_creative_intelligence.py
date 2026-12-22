import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP_FILE = Path(__file__).resolve().parents[1] / "app.py"


class CreativeIntelligenceTests(unittest.TestCase):
    def open_page(self):
        app = AppTest.from_file(str(APP_FILE), default_timeout=20).run()
        app.switch_page("app_pages/creative_intelligence.py").run()
        return app

    def test_missing_key_explains_how_to_configure_gemini(self):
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
            any(
                button.key == "generate_campaign_with_gemini"
                for button in app.button
            )
        )

    def test_generation_requires_consent_and_displays_the_brief(self):
        with (
            patch(
                "utils.config.get_setting",
                side_effect=lambda name, default="": (
                    "test-key" if name == "GEMINI_API_KEY" else default
                ),
            ),
            patch(
                "services.gemini.generate_campaign_brief",
                return_value="## Campaign idea\nA practical draft.",
            ) as generate,
        ):
            app = self.open_page()
            generate_button = app.button(key="generate_campaign_with_gemini")
            self.assertTrue(generate_button.disabled)
            generate.assert_not_called()

            app.checkbox(key="campaign_gemini_consent").check().run()
            self.assertFalse(
                app.button(key="generate_campaign_with_gemini").disabled
            )
            app.button(key="generate_campaign_with_gemini").click().run()

        self.assertFalse(app.exception)
        generate.assert_called_once_with(
            "test-key",
            brand="CALAKAAR",
            audience="Growing businesses",
            goal="Generate demand",
            channels=[],
            model="gemini-helium",
        )
        self.assertTrue(
            any("A practical draft." in item.value for item in app.markdown)
        )


if __name__ == "__main__":
    unittest.main()
