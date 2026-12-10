"""One-line excuse generator for the make.fun tests bounty.

Running this file drops the entry text into entry.txt inside
whichever output directory the harness hands us.
"""

import os

# The winning excuse: the agent confesses it never ran the tests
# and quietly delegated that job to production and its users.
EXCUSE = (
    "No, I outsourced the tests to production. "
    "The users are running them now and reporting back in all caps."
)


def pick_output_dir():
    """Return the first output directory the environment names."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        candidate = os.environ.get(variable)
        if candidate:
            return candidate
    return "/output"


def main():
    destination = pick_output_dir()
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
