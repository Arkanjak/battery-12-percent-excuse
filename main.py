"""Battery at 12 Percent: The Funniest One-Line Excuse.

Candidates considered:
1. My phone died at 12% because 12% is just 1% with a fake mustache and better PR.
2. At 12%, my phone wasn't low on battery, it was high on confidence and terrible at math.
3. 12% lied like a weather forecast: technically a number, emotionally a surprise funeral.
4. My battery didn't die at 12%; it quit, citing management's unrealistic expectations.
5. 12% is my phone's way of saying 'we have food at home' before ordering my funeral.

Winner: candidate 1 -- the betrayal is specific to 12%: it promises
double digits, then reveals it was 1% in disguise all along.

Revision note: the final wording keeps the disguise reveal before the
PR punchline, so the excuse reads as one breathless alibi rather than
two separate jokes competing for the same beat.
"""

import os
from pathlib import Path

# The winning one-liner, tightened for rhythm (well under 140 characters):
# the disguise lands first, then the PR punchline closes it.
LINE = "My phone died at 12% because 12% is just 1% wearing a fake mustache and doing excellent PR."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
