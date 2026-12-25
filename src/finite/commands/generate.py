import typer

app = typer.Typer()


@app.command(name="generate", help="Generate the wallpaper.")
def generate():
    pass
