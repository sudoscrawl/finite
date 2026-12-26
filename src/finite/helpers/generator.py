import math


class Generator:
    def __init__(self, total_days: int, days_lived: int):
        self.total_days = total_days
        self.days_lived = days_lived
        self.days_remaining = total_days - days_lived

        self.width = 2560
        self.height = 1440

        self.bg_color = (10, 1, 1)
        self.fg_color = (52, 213, 154)
        self.rem_color = (39, 41, 43)

        self.margin = (160, 140)

        self.gap = 2
        self.radius = 1

    def compute_grid(self) -> None:
        avail_w = self.width - 2 * self.margin[0]
        avail_h = self.height - 2 * self.margin[1]

        aspect_ratio = avail_w / avail_h

        self.cols = math.ceil(math.sqrt(self.total_days * aspect_ratio))
        self.rows = math.ceil(self.total_days / self.cols)

        cell_w = (avail_w - (self.cols - 1) * self.gap) / self.cols
        cell_h = (avail_h - (self.rows - 1) * self.gap) / self.rows

        self.cell_size = max(1, min(cell_w, cell_h))

    def create_image(self):
        # Placeholder for image generation logic
        pass
