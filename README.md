# cookiecutter-biopython-cli

A [cookiecutter](https://cookiecutter.readthedocs.io/) template for bioinformatics Python CLI tools.

Batteries included: **src layout**, **setuptools-scm** versioning, **Click** CLI, **pytest**, **GitHub Actions** CI + **PyPI trusted publishing**.

## Quick Start

```bash
pip install cookiecutter
cookiecutter gh:tmsincomb/cookiecutter-biopython-cli
```

Or from a local clone:

```bash
cookiecutter ~/Dropbox/repos/cookiecutter-biopython-cli/
```

## What You Get

```
my_bio_tool/
├── .github/workflows/
│   ├── ci.yml           # Multi-OS, multi-Python CI matrix
│   └── publish.yml      # PyPI trusted publishing (OIDC)
├── src/my_bio_tool/
│   ├── __init__.py      # Version from importlib.metadata
│   └── cli.py           # Click CLI with --version
├── tests/
│   ├── conftest.py      # Shared fixtures
│   └── test_cli.py      # CLI smoke tests
├── examples/
│   └── example.fasta    # Sample FASTA (optional)
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml       # setuptools-scm, entry points, classifiers
```

## Template Variables

| Variable | Default | Description |
|---|---|---|
| `project_name` | `my-bio-tool` | Human-readable project name (hyphens OK) |
| `project_slug` | auto | Underscored name derived from `project_name` |
| `package_name` | auto | Python package name (same as slug) |
| `description` | `A bioinformatics CLI tool` | One-line project description |
| `author_name` | `Troy Sincomb` | Author full name |
| `author_email` | `troysincomb@gmail.com` | Author email |
| `github_username` | `tmsincomb` | GitHub username/org |
| `python_min_version` | `3.9` | Minimum Python version |
| `license` | `MIT` | License type |
| `cli_framework` | `click` | CLI framework |
| `include_example_fasta` | `yes` | Include example FASTA file |

## After Generation

```bash
cd my_bio_tool
git init && git tag v0.0.1
pip install -e ".[dev]"
pytest -v
my_bio_tool --version
```

## Key Patterns

- **src layout** — best practice for importable packages, avoids import confusion
- **setuptools-scm** — version derived from git tags, zero manual version bumps
- **Click CLI** — entry point registered in `pyproject.toml`
- **GitHub Actions CI** — tests on Ubuntu, macOS, Windows across Python versions
- **Trusted PyPI publishing** — OIDC-based, no stored API tokens
- **pytest with doctest support** — `doctest_optionflags` enabled in pyproject.toml

## License

MIT
