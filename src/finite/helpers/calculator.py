import pendulum


class Calculator:
    def __init__(self, dob: pendulum.DateTime, expectancy: int):
        self.dob = dob
        self.expectancy = expectancy
        self.total_days = self.expectancy * 365

    def calculate_days_lived(self) -> int:
        today = pendulum.now()
        days_lived = (today - self.dob).days
        return days_lived
