"""Unit tests for chart release dates and naming conventions."""

import unittest
from datetime import date
from main import png_name, product_date, release_range, russian_date_range


class DateRuleTests(unittest.TestCase):
    """Check date conversion helpers used by the release workflow."""

    def test_wednesday_folder_uses_tuesday_chart_date(self):
        """A Wednesday release folder contains Tuesday's chart products."""
        self.assertEqual(product_date(date(2026, 10, 21)), date(2026, 10, 20))

    def test_date_phrase(self):
        """Format the weekly period with the required Russian month name."""
        self.assertEqual(
            russian_date_range(date(2026, 10, 20)), "18-20 октября 2026 года"
        )

    def test_release_period_is_sunday_to_tuesday(self):
        """Return the expected Sunday-to-Tuesday period."""
        self.assertEqual(
            release_range(date(2026, 10, 20)), (date(2026, 10, 18), date(2026, 10, 20))
        )

    def test_region_png_names(self):
        """Use the standardized date and region in the PNG filename."""
        self.assertEqual(
            png_name(date(2026, 10, 20), "Восток"), "2026_10_18-20_Восток.png"
        )

    def test_region_png_names_across_month_boundary(self):
        """Include the ending month when the release period crosses a month."""
        self.assertEqual(
            png_name(date(2026, 12, 1), "Запад"),
            "2026_11_29-12_01_Запад.png",
        )

    def test_region_png_names_across_year_boundary(self):
        """Include the full ending date when the release period crosses a year."""
        self.assertEqual(
            png_name(date(2027, 1, 1), "Восток"),
            "2026_12_30-2027_01_01_Восток.png",
        )


if __name__ == "__main__":
    unittest.main()
