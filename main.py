"""One-Sentence Engineer Horror entry.

Draft candidates considered:
- The migration finished, and the old database is still receiving writes from somewhere.
- The backups restore cleanly; they just contain records from next Tuesday.
- Nothing is paging because alerting was migrated to the cluster that is down.
- The queue is empty, the workers are idle, and customers keep receiving the same email.
- We revoked that key in 2023, so the successful logins are probably just delayed.
- The failover worked, and the new primary has never heard of our customers.
- Both regions are primary now, and customers have been paying into both since Friday.
- All replicas agree, which is how we know none has seen a write since Tuesday.

Polish round: the split-brain line was vivid but a familiar trope, so it was
revised toward the quieter horror underneath it. The final sentence opens as
relief -- the replicas agree at last -- and only then reveals that what they
agree on is a shared, identical loss of payment history. Consistency, the
thing every distributed-systems engineer prays for, becomes the evidence of
the disaster, and it does so in 76 flat characters.
"""

import os
from pathlib import Path

SENTENCE = (
    "The replicas finally agree: each is missing the same "
    "three days of payments."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
