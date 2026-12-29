import pendulum
import rich
import typer

from finite.helpers.calculator import Calculator
from finite.helpers.generator import Generator
from finite.helpers.json import json_config

app = typer.Typer()
console = rich.console.Console()

@app.command(name="generate", help="Generate the wallpaper.")
def generate():
    dob = json_config.get("dob")
    dob = pendulum.from_format(dob, "YYYY-MM-DD") if dob else None
    life_expectancy = int(json_config.get("life_expectancy") or 0)

    if not dob or not life_expectancy:
        console.print(
            "[bold red]Error:[/bold red] finite has not been initialized. Please run [bold yellow]finite init[/bold yellow] first."
        )
        raise typer.Exit(code=1)

    calculator = Calculator(dob, life_expectancy)

    total_weeks = calculator.total_weeks
    weeks_lived = calculator.calculate_weeks_lived()

    generator = Generator(total_weeks, weeks_lived)

    try:
        output_path = generator.create_image()
        console.print(
            f"[bold green]Success:[/bold green] Wallpaper saved to {output_path}",
            soft_wrap=True,
        )
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] Failed to generate wallpaper. {str(e)}")
        raise typer.Exit(code=1)
