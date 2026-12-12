import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from reading_list import main, titles_for

SAMPLE = Path(__file__).with_name("sample.json")


class ReadingListTests(unittest.TestCase):
    def test_titles_keep_input_order(self):
        entries = [{"title": "First", "read": True}, {"title": "Second", "read": False}]
        self.assertEqual(titles_for(entries), ["First", "Second"])

    def test_cli_lists_all_titles_by_default(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(main([str(SAMPLE)]), 0)
        self.assertEqual(
            output.getvalue().splitlines(),
            ["Designing reliable queues", "A guide to accessible forms", "Smaller database migrations"],
        )

    def test_empty_list(self):
        self.assertEqual(titles_for([]), [])
