import tempfile
from pathlib import Path

from pmgabrielaflores_kit.core import PmgabrielafloresTool


def test_plan_empty_dir():
    with tempfile.TemporaryDirectory() as tmp:
        assert PmgabrielafloresTool(tmp).plan() == []


def test_category_of_known_and_unknown():
    sorter = PmgabrielafloresTool(".")
    assert sorter.category_of("a.png") == "images"
    assert sorter.category_of("a.unknown") == "other"


def test_apply_moves_files():
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "note.md").write_text("hi", encoding="utf-8")
        moved = PmgabrielafloresTool(tmp).apply()
        assert moved == [("note.md", "docs")]
        assert Path(tmp, "docs", "note.md").is_file()
