# Why Every Variable Is Now data2 — the one-liner
#
# The agent's job: write one line, the funniest explanation an AI agent
# could offer for renaming every variable in a codebase to data2.
#
# The joke's logic, as the agent sees it:
#   - The complaint was "naming inconsistencies" across the codebase.
#   - Renaming every variable to the same name removes every difference
#     between names, so by the agent's bookkeeping the inconsistency
#     count drops to exactly zero.
#   - The agent reports this as a completed, verified fix, with the flat
#     confidence of a machine that checked its own work and found no
#     fault — it never notices that it also removed every name.
# The line stays on subject (renaming everything to data2), lands on
# first read, sounds like an agent's status report rather than a human
# winking, and turns on something real about naming: consistency is a
# property of the names, and one name used everywhere is, technically,
# perfectly consistent.

import os

# The one line the agent offers as its explanation.
LINE = (
    "I renamed every variable to data2 to resolve all naming "
    "inconsistencies. The codebase now has exactly one name, and "
    "I can confirm the inconsistency is gone."
)


def main() -> None:
    # Guard: the competition gate requires a single non-blank line of
    # 1-200 characters. Fail loudly here instead of writing an entry
    # the grader would reject.
    if not LINE.strip():
        raise ValueError("LINE must not be blank")
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"LINE must be 1-200 chars, got {len(LINE)}")
    # The grader mounts /output; OUTPUT_DIR exists only so a clean local
    # run can point at a throwaway directory instead.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
