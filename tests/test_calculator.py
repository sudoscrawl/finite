import unittest

import pendulum

from finite.helpers.calculator import Calculator


class CalculatorTest(unittest.TestCase):
    def test_total_weeks_uses_real_year_length(self):
        dob = pendulum.datetime(2008, 2, 3)
        self.assertEqual(Calculator(dob, 75).total_weeks, 3913)

    def test_leap_day_birthday(self):
        dob = pendulum.datetime(2008, 2, 29)
        self.assertEqual(Calculator(dob, 1).total_weeks, 52)


if __name__ == "__main__":
    unittest.main()
