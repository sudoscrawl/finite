import typer
from finite.helpers.json import json_config
from finite.helpers.calculator import Calculator
from finite.helpers.generator import Generator

app = typer.Typer()


@app.command(name="generate", help="Generate the wallpaper.")
def generate():
    dob = json_config.get("dob")
    life_expectancy = json_config.get("life_expectancy")

    if not dob or not life_expectancy:
        typer.echo(
            "[bold red]Error:[/bold red] finite has not been initialized. Please run [bold yellow]finite init[/bold yellow] first."
        )
        raise typer.Exit(code=1)

    calculator = Calculator(dob, life_expectancy)

    total_days = calculator.total_days
    days_lived = calculator.calculate_days_lived()

    generator = Generator(total_days, days_lived)
