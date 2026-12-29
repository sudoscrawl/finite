import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from finite.helpers.json import json_config
from finite.main import app


class InitTest(unittest.TestCase):
    def test_asks_again_until_answers_are_valid(self):
        answers = ["03-02-2008", "2008-02-31", "2999-01-01", "2008-02-03"]
        answers += ["abc", "-5", "0", "2000", "75"]

        with tempfile.TemporaryDirectory() as tmp:
            config_file = Path(tmp) / "config.json"
            with (
                patch.object(json_config, "config_file", config_file),
                patch.object(json_config, "config_data", {}),
            ):
                result = CliRunner().invoke(app, ["init"], input="\n".join(answers) + "\n")
                self.assertEqual(result.exit_code, 0, result.output)
                self.assertEqual(
                    json_config.config_data,
                    {"dob": "2008-02-03", "life_expectancy": 75},
                )


if __name__ == "__main__":
    unittest.main()
