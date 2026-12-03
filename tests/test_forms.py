"""Static checks on the GitHub issue forms."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FORM = ROOT / ".github/ISSUE_TEMPLATE/access-request.yml"


def form() -> dict:
    return yaml.safe_load(FORM.read_text(encoding="utf-8"))


def inputs() -> dict:
    return {item["id"]: item for item in form()["body"] if "id" in item}


def test_access_request_form_shape():
    data, fields = form(), inputs()
    assert data["title"] == "Access request" and data["labels"] == ["access-request"]
    assert fields["type"]["type"] == "dropdown"
    assert fields["type"]["attributes"]["options"] == ["contributor", "maintainer"]
    assert fields["type"]["validations"]["required"] is True
    assert fields["about"]["type"] == "textarea"
    assert fields["about"]["attributes"]["label"] == "About you and your experience"
    assert fields["about"]["validations"]["required"] is False


def test_access_request_form_has_no_project_field():
    for key, item in inputs().items():
        label = item["attributes"]["label"].lower()
        assert not any(word in key or word in label for word in ("project", "repo")), key


def test_access_request_form_explains_who_applies():
    text = " ".join(item["attributes"]["value"] for item in form()["body"] if item["type"] == "markdown")
    text += " " + inputs()["about"]["attributes"].get("description", "")
    for phrase in ("tracked", "eligible", "contributor first", "Do not name"):
        assert phrase in text, phrase


def test_launch_lists_access_request_label():
    assert "`access-request`" in (ROOT / "LAUNCH.md").read_text(encoding="utf-8")
