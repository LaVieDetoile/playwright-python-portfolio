from __future__ import annotations

from pathlib import Path

SUMMARY_PATH = Path("test_results/step_summary.md")


def main() -> None:
    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_PATH.write_text(
        "\n".join(
            [
                "# Playwright Portfolio Test Summary",
                "",
                "This file is generated as a lightweight example of how a framework can publish run notes.",
                "",
                "Artifacts to review after failures:",
                "- `test_results/screenshots/`",
                "- `test_results/videos/`",
                "- `test_results/traces/`",
                "- `test_results/report.html`",
                "",
            ]
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
