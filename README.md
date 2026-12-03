# Dead Code Hunter CLI

Stop letting dead code bloat your repository, confuse new hires, and slow down refactoring.

`dead-code-hunter` is a lightning-fast, zero-dependency Python CLI tool that parses your Abstract Syntax Tree (AST) to precisely detect unreferenced functions, classes, methods, and unused imports.

## Features
- **Zero Runtime Dependencies**: Pure Python standard library (`ast`, `argparse`, `json`).
- **CI/CD Friendly**: Exits with status code `1` when dead code is detected, `0` when clean.
- **JSON & Terminal Output**: Human-readable report by default or `--json` for CI dashboards.

## Installation
```bash
pip install .
```

Or download the ready-to-use release archive (`dead-code-hunter.zip`) from the [GitHub Releases](https://github.com/gene42889/dead-code-hunter/releases) page.

## Usage
```bash
# Scan a directory (exits 1 if dead code is found)
dead-code-hunter src/

# Output structured JSON
dead-code-hunter src/ --json
```

## Testing
```bash
pytest
```

## Sponsor & Pro Support (Base USDC)
This tool is released as open-core software under the MIT License.

If `dead-code-hunter` saves your team engineering hours, or if you want **Pro Support / Team License ($19.00)** (priority bug fixes, custom AST ignore rules, and CI workflow integration):

- **Network**: Base (Ethereum L2)
- **Token**: USDC (or ETH)
- **Wallet Address**: `0x55C8eA30A6bd6175A73d74EB5FacD115A758d4a0`

Include your GitHub handle or issue link in a GitHub issue after sending Base USDC for priority Pro support.
