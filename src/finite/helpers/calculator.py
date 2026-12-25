import pendulum
class Calculator:
    def __init__(self, dob: pendulum.DateTime, expectancy: int):
        self.dob = dob
        self.expectancy = expectancy
        self.total_days = self.expectancy * 365
