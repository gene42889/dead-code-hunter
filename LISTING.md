# Dead Code Hunter CLI

**Unearth unused functions, classes, and imports across your Python codebase instantly.**

Price: $19.00

Target Audience: Python backend developers and tech leads cleaning up legacy codebases or maintaining strict code hygiene.

# Dead Code Hunter CLI

Stop letting dead code bloat your repository, confuse new hires, and slow down refactoring.

`dead-code-hunter` is a lightning-fast, zero-dependency Python CLI tool that parses your Abstract Syntax Tree (AST) to precisely detect unreferenced functions, classes, methods, and unused imports.

## Why Developers Love It
- **Zero External Dependencies**: Runs purely on Python standard library AST and argparse.
- **Lightning Fast**: Scans thousands of lines of Python code in milliseconds.
- **CI/CD Friendly**: Returns non-zero exit codes when dead code is found, perfect for pre-commit hooks and GitHub Actions.
- **Actionable Reports**: Outputs clean terminal reports or JSON for custom dashboards.

## Quick Start
```bash
# Install or run directly
python -m dead_code_hunter scan src/
```
