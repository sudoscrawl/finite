import pendulum


class Calculator:
    def __init__(self, dob: pendulum.DateTime, expectancy: int):
        self.dob = dob
        self.expectancy = expectancy
        end = dob.add(years=expectancy)
        self.total_weeks = (end.date() - dob.date()).days // 7

    def calculate_weeks_lived(self) -> int:
        today = pendulum.now()
        return (today.date() - self.dob.date()).days // 7
