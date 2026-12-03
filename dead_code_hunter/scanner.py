import ast
import os
from pathlib import Path
from typing import Dict, List, Set, Tuple


class DefinitionCollector(ast.NodeVisitor):
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.definitions: List[Tuple[str, int, str]] = []  # (name, lineno, type)
        self.references: Set[str] = set()
        self.imported_names: Set[str] = set()

    def visit_FunctionDef(self, node: ast.FunctionDef):
        # Skip special magic methods like __init__, __str__, etc.
        if not (node.name.startswith("__") and node.name.endswith("__")):
            self.definitions.append((node.name, node.lineno, "function"))
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef):
        if not (node.name.startswith("__") and node.name.endswith("__")):
            self.definitions.append((node.name, node.lineno, "async_function"))
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef):
        self.definitions.append((node.name, node.lineno, "class"))
        self.generic_visit(node)

    def visit_Name(self, node: ast.Name):
        if isinstance(node.ctx, ast.Load):
            self.references.add(node.id)
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute):
        self.references.add(node.attr)
        self.generic_visit(node)

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            name = alias.asname or alias.name
            base_name = name.split(".")[0]
            self.imported_names.add(base_name)
            self.references.add(base_name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        for alias in node.names:
            name = alias.asname or alias.name
            self.imported_names.add(name)
            self.references.add(name)
        self.generic_visit(node)


def scan_codebase(root_dir: str) -> Dict[str, List[Dict]]:
    path = Path(root_dir)
    python_files = list(path.glob("**/*.py"))

    file_collectors: Dict[str, DefinitionCollector] = {}
    all_references: Set[str] = set()

    # First pass: collect all definitions and local references
    for py_file in python_files:
        # Skip hidden or virtual env directories
        if any(part.startswith(".") or part in ("venv", "env", "__pycache__") for part in py_file.parts):
            continue

        try:
            content = py_file.read_text(encoding="utf-8")
            tree = ast.parse(content, filename=str(py_file))
        except (SyntaxError, UnicodeDecodeError):
            continue

        collector = DefinitionCollector(str(py_file))
        collector.visit(tree)
        file_collectors[str(py_file)] = collector
        all_references.update(collector.references)

    # Second pass: identify unreferenced definitions
    results: Dict[str, List[Dict]] = {}
    for filepath, collector in file_collectors.items():
        dead_items = []
        for name, lineno, def_type in collector.definitions:
            # If name is defined in this file and never referenced across the whole codebase
            # (excluding its own definition occurrence)
            if name not in all_references:
                dead_items.append({
                    "name": name,
                    "lineno": lineno,
                    "type": def_type
                })
        if dead_items:
            results[filepath] = dead_items

    return results
