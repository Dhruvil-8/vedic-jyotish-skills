from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "vedic-jyotish"

sys.path.insert(0, str(ROOT / "scripts"))
import check_links  # noqa: E402
import check_skill  # noqa: E402


def test_skill_contract(capsys):
    assert check_skill.main() == 0
    assert "SKILL.md OK" in capsys.readouterr().out


def test_links_and_anchors(capsys):
    assert check_links.main() == 0
    assert "All relative links and anchors resolve" in capsys.readouterr().out


def test_pyjhora_engine_is_documented():
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    guide = SKILL / "assets" / "pyjhora-adapter-guide.md"
    assert guide.exists(), "PyJHora adapter guide missing"
    assert "dhruvil8-pyjhora.hf.space/mcp/" in body
    assert "pyjhora-adapter-guide.md" in body
    # Intake gate: engine-choice consent + accuracy/uncertainty education present
    assert "Engine choice" in body and "uncertainty" in body.lower()
    intake = (SKILL / "assets" / "intake-checklist.md").read_text(encoding="utf-8")
    assert "dhruvil8-pyjhora.hf.space" in intake
    assert "not sure about" in intake
    assert "±" in intake or "uncertain" in intake.lower()
    # Strict fill-in format + read-back confirmation (prevents wrong-format input)
    assert "YYYY-MM-DD" in intake and "HH:MM:SS" in intake
    assert "Read-back" in intake
    assert "read the parsed values back" in body.lower()
    # Expanded engine coverage is documented (tools + bhava-chalit guardrail)
    assert "get_bhava_chalit_chart" in body and "list_eclipses" in body
    guide_text = guide.read_text(encoding="utf-8")
    assert "sodhana" in guide_text.lower()
    assert "bhava-chalit" in guide_text and "whole-sign" in guide_text
    # Everyday trigger phrasings (description must carry layperson wording)
    assert "astrology reading" in body and "meri kundali batao" in body
    assert "what does my chart say" in body


def test_reference_map_covers_every_reference():
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for path in (SKILL / "references").glob("*.md"):
        assert f"references/{path.name}" in body, f"{path.name} is not in the map"


def test_readme_lists_every_reference_and_asset():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in (SKILL / "references").glob("*.md"):
        assert path.name in readme, f"{path.name} is missing from README layout"
    for path in (SKILL / "assets").glob("*.md"):
        assert path.name in readme, f"{path.name} is missing from README layout"


def test_no_stale_reference_count():
    for path in [SKILL / "SKILL.md", ROOT / "docs" / "architecture.md"]:
        text = path.read_text(encoding="utf-8").lower()
        assert "fourteen" not in text, f"{path} still claims fourteen references"


def test_no_superseded_files():
    old = [
        "rasis-and-planets.md",
        "divisional-charts-koshas.md",
        "houses-lords-karakas.md",
        "dasha-and-timing.md",
        "annual-muhurta-mundane.md",
        "synthesis-and-ethics.md",
    ]
    for name in old:
        assert not (SKILL / "references" / name).exists()
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts or "pdf" in path.parts:
                continue
            if path.name == "CHANGELOG.md":
                continue
            assert name not in path.read_text(encoding="utf-8"), (
                f"{path.relative_to(ROOT)} still references {name}"
            )


def test_disclaimer_is_present_in_user_facing_files():
    files = [
        ROOT / "README.md",
        ROOT / "DISCLAIMER.md",
        SKILL / "assets" / "report-template.md",
        SKILL / "assets" / "quick-answer-template.md",
        SKILL / "assets" / "examples" / "sample-chart-query.md",
    ]
    for path in files:
        text = path.read_text(encoding="utf-8").lower()
        assert "ai-generated" in text, path
        assert "not" in text and "advice" in text, path
