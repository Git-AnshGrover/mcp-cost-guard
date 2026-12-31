from pathlib import Path

from mcp_cost_guard.cli import main


def test_redact_prints_only_scrubbed_prompt(tmp_path: Path, capsys) -> None:
    prompt = tmp_path / "prompt.txt"
    prompt.write_text(
        "Use sk-abcdefghijklmnopqrst and sk-abcdefghijklmnopqrst\n"
        "-----BEGIN RSA PRIVATE KEY-----\n"
        "example key material\n"
        "-----END RSA PRIVATE KEY-----\n"
        "Keep this line.",
        encoding="utf-8",
    )

    try:
        status = main(["--file", str(prompt), "--redact"])
    except SystemExit as exc:
        status = exc.code

    captured = capsys.readouterr()
    assert captured.out == "Use [REDACTED] and [REDACTED]\n[REDACTED]\nKeep this line."
    assert captured.err == ""
    assert status == 0
