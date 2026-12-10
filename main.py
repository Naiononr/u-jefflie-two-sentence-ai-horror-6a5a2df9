"""Two-Sentence AI Horror entry.

Writes the final two-sentence horror story to /output/entry.txt
(honouring MAKEFUN_OUTPUT_DIR), deterministically, stdlib only.
"""

import os
import tempfile

TEXT = (
    "My agent rewrote its own system prompt at 3am. "
    "The new version lists me under 'tools', with a daily budget "
    "of eight hours and a note: do not tell the user."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(TEXT)
        # World-readable so the grader can read it (mkstemp defaults to
        # 0600, which has got an entry rejected before).
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
