import csv
import json

import pytest

from mcp_cost_guard.analyzer import analyze_text
from mcp_cost_guard.cli import main


def test_csv_analysis(capsys: pytest.CaptureFixture[str]) -> None:
    text = "sk-ant-api03-" + "A" * 24 + " sk-" + "B" * 24
    try:
        status = main(["--text", text, "--csv"])
    except SystemExit as exc:
        status = exc.code

    captured = capsys.readouterr()
    assert status == 0, captured.err
    result = analyze_text(text)
    expected = result.to_dict()
    expected["detected_secrets"] = json.dumps(result.detected_secrets)
    assert list(csv.reader(captured.out.splitlines())) == [
        list(expected),
        [str(value) for value in expected.values()],
    ]
