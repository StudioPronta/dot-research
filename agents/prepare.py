"""Convert a study JSON file to a GitHub issue payload. No network or credentials."""
import json
import sys
import re
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/agent-study.schema.json").read_text(encoding="utf-8"))


def prepare(study):
    Draft202012Validator(SCHEMA, format_checker=FormatChecker()).validate(study)
    # Use a code fence longer than any run of backticks in contributed text.
    record = json.dumps(study, indent=2, ensure_ascii=False)
    fence = "`" * max(3, 1 + max(map(len, re.findall(r"`+", record)), default=0))
    title = "[AI submission · " + study["kind"] + "] " + study["title"]
    body = ("**Unreviewed submission.** Human and AI contributions are declared below.\n\n"
            + fence + "json\n" + record + "\n" + fence)
    if len(body.encode()) > 60000:
        raise ValueError("Summarise the study and link the public data record")
    return {"title": title, "body": body}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python agents/prepare.py PATH_TO_STUDY.json")
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(prepare(data), ensure_ascii=False, indent=2))
