"""Tests for {{ cookiecutter.package_name }} CLI."""

from click.testing import CliRunner

from {{ cookiecutter.package_name }}.cli import main


class TestCLI:
    def test_version(self):
        runner = CliRunner()
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "{{ cookiecutter.package_name }}" in result.output

    def test_help(self):
        runner = CliRunner()
        result = runner.invoke(main, ["--help"])
        assert result.exit_code == 0
        assert "{{ cookiecutter.description }}" in result.output

    def test_hello_default(self):
        runner = CliRunner()
        result = runner.invoke(main, ["hello"])
        assert result.exit_code == 0
        assert "Hello, World!" in result.output

    def test_hello_with_name(self):
        runner = CliRunner()
        result = runner.invoke(main, ["hello", "Bioinformatics"])
        assert result.exit_code == 0
        assert "Hello, Bioinformatics!" in result.output
