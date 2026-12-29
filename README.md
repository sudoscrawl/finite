# finite

A memento mori wallpaper generator. It draws your life as a grid with one square per week: white for the weeks you have lived, grey for the ones left.

![Example wallpaper for someone born in 2000 with a life expectancy of 80](https://raw.githubusercontent.com/sudoscrawl/finite/main/docs/example.png)

## Install

Needs Python 3.14 or newer. With [uv](https://docs.astral.sh/uv/):

```sh
uv tool install finite-cli
```

## Use

Enter your date of birth and life expectancy once:

```sh
finite init
```

Then create the wallpaper:

```sh
finite generate
```

On Linux, the image is saved to `~/.local/share/finite/days-lived.png`. finite does not set it as your wallpaper, so point your wallpaper tool at that file and run `finite generate` again each week to keep it current.

To change your answers, run `finite init` again.

## Good to know

- The image is always 2560×1440.
- A year counts as 52 weeks, and extra grey squares fill out the rectangle, so the total is approximate.
