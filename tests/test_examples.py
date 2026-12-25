"""Keeps the examples working without any API key."""

import ast
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
SCRIPTS = sorted((ROOT / "langchain_basics").rglob("*.py"))
NOTEBOOKS = sorted(ROOT.rglob("*.ipynb"))
NO_KEY_NEEDED = [
    "2_prompts/chat_prompt_template.py",
    "2_prompts/message_placeholder.py",
    "6_loaders/csv_loader.py",
    "6_loaders/directory_loader.py",
    "6_loaders/pdf_loader.py",
    "7_splitters/by_length.py",
    "7_splitters/by_structure.py",
    "7_splitters/markdown.py",
]
SECRET = re.compile(
    r"AIza[\w-]{30,}|hf_[A-Za-z0-9]{25,}|gsk_[A-Za-z0-9]{20,}|sk-(?:proj-|ant-)[\w-]{20,}|api_key=[0-9a-f]{32}"
)


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_every_import_exists(script):
    """LangChain moves things often. This fails when an import stops working."""
    for node in ast.walk(ast.parse(script.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            for name in node.names:
                importlib.import_module(name.name)
        elif isinstance(node, ast.ImportFrom):
            module = importlib.import_module(node.module)
            for name in node.names:
                assert hasattr(module, name.name), f"{node.module} has no {name.name}"


@pytest.mark.parametrize("name", NO_KEY_NEEDED)
def test_script_runs(name):
    done = subprocess.run([sys.executable, ROOT / "langchain_basics" / name], capture_output=True, text=True, timeout=120)
    assert done.returncode == 0, done.stderr
    assert done.stdout.strip()


@pytest.mark.parametrize("notebook", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_is_valid(notebook):
    assert json.loads(notebook.read_text(encoding="utf-8"))["cells"]


def test_no_keys_in_the_repo():
    files = [p for p in ROOT.rglob("*") if p.suffix in {".py", ".ipynb", ".md", ".json", ".txt"} and ".venv" not in p.parts]
    found = [str(p.relative_to(ROOT)) for p in files if SECRET.search(p.read_text(encoding="utf-8"))]
    assert not found
