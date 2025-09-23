import unittest
from scraper import parse_matches

class TestScraper(unittest.TestCase):

    def test_parse_matches_from_static_file(self):
        """
        Tests the parse_matches function using a static, minimal HTML file
        to ensure the core parsing logic is correct.
        """
        with open("test_page.html", "r", encoding="utf-8") as f:
            html_content = f.read()

        self.assertTrue(html_content, "Test HTML file could not be read or is empty.")

        data = parse_matches(html_content)

        # Check that the function returns a list of the correct length
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 2, "Expected to parse exactly 2 matches from the test HTML.")

        # Check the data for the first match
        first_match = data[0]
        self.assertIsInstance(first_match, dict)
        self.assertEqual(first_match.get("status"), "Terminé")
        self.assertEqual(first_match.get("home_team"), "Augsburg")
        self.assertEqual(first_match.get("away_team"), "Mayence")
        self.assertEqual(first_match.get("home_score"), "1")
        self.assertEqual(first_match.get("away_score"), "4")

        # Check the data for the second match
        second_match = data[1]
        self.assertIsInstance(second_match, dict)
        self.assertEqual(second_match.get("status"), "Mi-temps")
        self.assertEqual(second_match.get("home_team"), "Fulham")
        self.assertEqual(second_match.get("away_team"), "Brentford")
        self.assertEqual(second_match.get("home_score"), "2")
        self.assertEqual(second_match.get("away_score"), "1")

if __name__ == '__main__':
    unittest.main()
