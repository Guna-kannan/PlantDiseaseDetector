"""Consistency checks that run without TensorFlow or the trained model.

The class list in src/model.py, the disease metadata in src/predictor.py,
and the supported-classes table in README.md must always describe the
same set of classes. These tests parse the source files with ``ast``
instead of importing them, so they stay fast and dependency-light in CI.
"""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _assigned_literal(path: Path, name: str):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == name:
                    return ast.literal_eval(node.value)
    raise AssertionError(f"{name} not found in {path}")


def _class_names() -> list[str]:
    return _assigned_literal(ROOT / "src" / "model.py", "CLASS_NAMES")


def _disease_info() -> dict:
    return _assigned_literal(ROOT / "src" / "predictor.py", "DISEASE_INFO")


def test_fifteen_supported_classes() -> None:
    class_names = _class_names()
    assert len(class_names) == 15
    assert len(set(class_names)) == 15


def test_disease_info_covers_every_class() -> None:
    assert set(_disease_info()) == set(_class_names())


def test_disease_info_entries_are_complete() -> None:
    for class_name, info in _disease_info().items():
        assert info["description"].strip(), class_name
        assert info["treatment"].strip(), class_name
        assert info["severity"] in {"None", "Moderate", "High"}, class_name


def test_healthy_classes_have_no_severity() -> None:
    for class_name, info in _disease_info().items():
        if class_name.endswith("healthy"):
            assert info["severity"] == "None", class_name


def test_readme_documents_every_class() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for class_name in _class_names():
        assert class_name in readme, f"{class_name} missing from README.md"
