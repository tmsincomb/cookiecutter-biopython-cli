# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Install

```bash
pip install {{ cookiecutter.project_slug }}
```

## Development

```bash
git clone https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.project_slug }}.git
cd {{ cookiecutter.project_slug }}
pip install -e ".[dev]"
```

## Usage

```bash
{{ cookiecutter.package_name }} --help
{{ cookiecutter.package_name }} hello
{{ cookiecutter.package_name }} hello YourName
```

## Testing

```bash
pytest -v
```

## Releasing

Version is managed automatically by [setuptools-scm](https://github.com/pypa/setuptools-scm) from git tags:

```bash
git tag v0.1.0
git push origin v0.1.0
```

PyPI publishing is handled by GitHub Actions via trusted publishing (OIDC). Configure your PyPI project to trust the `publish.yml` workflow.

## License

{{ cookiecutter.license }}
