import math

import platformdirs
from PIL import Image, ImageDraw
from pathlib import Path

class Generator:
    def __init__(self, total_weeks: int, weeks_lived: int):
        self.total_weeks = total_weeks
        self.weeks_lived = weeks_lived
        self.weeks_remaining = total_weeks - weeks_lived

        self.width = 2560
        self.height = 1440

        self.bg_color = (10, 1, 1)
        self.fg_color = (255, 255, 255)
        self.rem_color = (39, 41, 43)

        self.margin = (480, 340)

        self.gap = 2
        self.radius = 1

    def compute_grid(self) -> None:
        avail_w = self.width - 2 * self.margin[0]
        avail_h = self.height - 2 * self.margin[1]

        aspect_ratio = avail_w / avail_h

        self.cols = math.ceil(math.sqrt(self.total_weeks * aspect_ratio))
        self.rows = math.ceil(self.total_weeks / self.cols)

        cell_w = (avail_w - (self.cols - 1) * self.gap) / self.cols
        cell_h = (avail_h - (self.rows - 1) * self.gap) / self.rows

        self.cell_size = math.floor(min(cell_w, cell_h))

        self.grid_w = self.cols * self.cell_size + (self.cols - 1) * self.gap
        self.grid_h = self.rows * self.cell_size + (self.rows - 1) * self.gap

        self.grid_x = (self.width - self.grid_w) / 2
        self.grid_y = (self.height - self.grid_h) / 2

    def create_image(self) -> None:
        self.compute_grid()

        output_path = platformdirs.user_data_dir("finite") + "/days-lived.png"

        img = Image.new("RGB", (self.width, self.height), self.bg_color)
        draw = ImageDraw.Draw(img)

        idx = 0

        for col in range(self.cols):
            for row in range(self.rows):
                if idx >= self.total_weeks:
                    break

                x0 = self.grid_x + col * (self.cell_size + self.gap)
                y0 = self.grid_y + row * (self.cell_size + self.gap)

                x1 = x0 + self.cell_size
                y1 = y0 + self.cell_size

                color = self.fg_color if idx < self.weeks_lived else self.rem_color

                draw.rounded_rectangle([x0, y0, x1, y1], radius=self.radius, fill=color)

                idx += 1
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        img.save(output_path, "PNG")
