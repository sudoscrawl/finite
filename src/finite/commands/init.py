import pendulum
import typer

from finite.helpers.json import json_config

app = typer.Typer()


def parse_dob(value: str) -> pendulum.DateTime:
    try:
        dob = pendulum.from_format(value, "YYYY-MM-DD")
    except ValueError:
        raise typer.BadParameter("enter a real date as YYYY-MM-DD, like 2000-01-31.")
    if dob.date() > pendulum.now().date():
        raise typer.BadParameter("date of birth cannot be in the future.")
    return dob


def parse_life_expectancy(value: str) -> int:
    try:
        years = int(value)
    except ValueError:
        years = 0
    if not 1 <= years <= 150:
        raise typer.BadParameter("enter a whole number of years from 1 to 150.")
    return years


@app.command(
    name="init", help="Initialize finite with your date of birth and life expectancy."
)
def init() -> None:
    """
    Configure your dob and life expectancy using this function.
    """

    dob = typer.prompt(
        "Enter your date of birth (YYYY-MM-DD)", value_proc=parse_dob
    )
    life_expectancy = typer.prompt(
        "Enter your life expectancy in years", value_proc=parse_life_expectancy
    )

    json_config.set("dob", dob.to_date_string())
    json_config.set("life_expectancy", life_expectancy)

    json_config.save()

    typer.echo("finite has been initialized with the following values:")
    typer.echo(f"Date of Birth: {dob.to_date_string()}")
    typer.echo(f"Life Expectancy: {life_expectancy} years")
    raise typer.Exit()
