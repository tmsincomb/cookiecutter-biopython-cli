"""Click CLI for {{ cookiecutter.package_name }}."""

import click

from {{ cookiecutter.package_name }} import __version__


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(version=__version__, prog_name="{{ cookiecutter.package_name }}")
def main():
    """{{ cookiecutter.description }}."""


@main.command()
@click.argument("name", default="World")
def hello(name):
    """Say hello (example command — replace me)."""
    click.echo(f"Hello, {name}!")
