from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
NAMES = ("writing", "polishing", "paper-xray", "paper-card", "literature-pipeline", "academic-search", "reviewer", "statistics")

def test_localized_entrypoints():
    for name in NAMES:
        text = (SKILLS / f"nature-{name}" / "SKILL.md").read_text(encoding="utf-8")
        assert "## Language policy (English and Korean)" in text
        assert "존댓말" in text
        assert "Do not select a Chinese output mode." in text

def test_manuscript_language_routes():
    for name in ("writing", "polishing"):
        root = SKILLS / f"nature-{name}"
        manifest = yaml.safe_load((root / "manifest.yaml").read_text(encoding="utf-8"))
        language = manifest["axes"]["language"]
        assert set(language["values"]) == {"en", "ko-to-en"}
        assert language["default"] == "en"
        for path in language["values"].values():
            assert (root / path).is_file()
        assert "en or ko-to-en" in (root / "SKILL.md").read_text(encoding="utf-8")
