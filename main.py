"""January optimism, audited.

A tiny ledger of one resolution and the exact moment it folded.
"""

import os.path

VOW = "no more snoozing my alarm"
FOLD_MOMENT = "January 1st, 9:04 AM"
EXCUSE_LEDGER = "the snooze button was warm and my willpower was still on holiday"


def audit_the_vow() -> str:
    return (
        f"I resolved {VOW}, then broke it on {FOLD_MOMENT} "
        f"because {EXCUSE_LEDGER}."
    )


def ledger_rules(entry: str) -> None:
    if not 0 < len(entry) <= 160:
        raise ValueError("entry must fit within 160 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("the audit fits on one line")
    if "resolved" not in entry or "broke" not in entry:
        raise ValueError("both the vow and the break must appear")
    if "January" not in entry:
        raise ValueError("the break must be dated to January")


def file_the_report() -> None:
    entry = audit_the_vow()
    ledger_rules(entry)
    folder = "/output"
    if not os.path.isdir(folder):
        os.makedirs(folder)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as ledger:
        ledger.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    file_the_report()
