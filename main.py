"""The Dog Reviews the Mailman — one-line entry.

Decision record (weighed before choosing; humour first, freshness second,
per the judge brief: dog's voice, the dog's side of the visit, a tight
one-liner with a turn at the end, specific to THIS dog and THIS mailman):

1. "Five stars. He comes every day, I bark every day, and neither of us
   has ever once admitted who's winning."
   Solid rhythm and a real rivalry, but "five stars" undercuts the
   grievance and the ending is a shrug, not a punchline. The joke could
   fit any daily visitor.

2. "I rate him one star: he delivers the post, dodges the gate, and has
   never once brought me a single treat."
   Good dog priorities (treats!) and a clear grievance, but it reads as a
   list of complaints with no turn at the end — it just stops.

3. "Every morning he sneaks up, slips paper through MY slot, then runs
   away. Coward. I give him one star and a daily chase."
   Strong suspicion angle and very dog ("MY slot"), but two sentences of
   setup make it baggy and the ending repeats the setup instead of
   flipping it.

4. CHOSEN — "He brings everyone else's mail, steals my stick, and still
   expects a wag. One star — would bark again."
   Wins on every judge criterion: it IS a review (star rating + "would
   bark again" riffs on "would buy again"), the grievance is the dog's
   own (mail for everyone else, stolen stick, expected wag), the
   vocabulary is pure dog, and the ending flips the complaint into a
   grudging endorsement — the dog hates him and will absolutely be back
   tomorrow. Fresh because the laugh is the contradiction (one star, but
   repeat customer), not a generic bark joke. It also survives the
   pairwise judge better than the others because its turn is structural
   — the rating and the verdict disagree — rather than depending on a
   single word the judge may or may not find funny.

The program writes exactly this one line (plus a trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

LINE = "He brings everyone else's mail, steals my stick, and still expects a wag. One star — would bark again."


def validate_line(line: str) -> None:
    """Enforce the gate: 1-200 chars, exactly one line, not only whitespace."""
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(line)}")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
