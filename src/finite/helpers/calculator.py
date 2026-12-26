import pendulum


class Calculator:
    def __init__(self, dob: pendulum.DateTime, expectancy: int):
        self.dob = dob
        self.expectancy = expectancy
        self.total_weeks = self.expectancy * 52

    def calculate_weeks_lived(self) -> int:
        today = pendulum.now()
        weeks_lived = (today - self.dob).weeks
        return weeks_lived
