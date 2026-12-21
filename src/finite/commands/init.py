import typer
from platformdirs import user_config_path
from finite.helpers.json import JSONConfig
import pendulum


app = typer.Typer()


@app.command(
    name="init", help="Initialize finite with your date of birth and life expectancy."
)
def init() -> None:
    """
    Configure your dob and life expectancy using this function.
    """

    dob = typer.prompt("Enter your date of birth (YYYY-MM-DD)")
    dob = pendulum.from_format(dob, "YYYY-MM-DD")
    life_expectancy = typer.prompt("Enter your life expectancy in years")

    config_dir = user_config_path("finite")

    json_config = JSONConfig(config_dir / "config.json")
    json_config.set("dob", dob.to_date_string())
    json_config.set("life_expectancy", life_expectancy)

    json_config.save()

    typer.echo("finite has been initialized with the following values:")
    typer.echo(f"Date of Birth: {dob.to_date_string()}")
    typer.echo(f"Life Expectancy: {life_expectancy} years")
    raise typer.Exit()
