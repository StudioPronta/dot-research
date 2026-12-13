"""Rebuild the public DOT-006 assignment list and audit a single collection."""
import argparse
import hashlib
import itertools
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean
import sys

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from url_audit.record import observation, validate as validate_url
from url_audit.summary import counts

VERSION = "0.1.0"
PLAN = ROOT / "questions" / f"plan-v{VERSION}.jsonl"
MARKETS = {"CH": ("Geneva", "fr"), "IT": ("Bologna", "it"), "BG": ("Sofia", "bg")}
SECTORS = ("restaurants", "garages")
SCHEMA = json.loads((ROOT / "runs/run.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build():
    """Each wave contains each prompt once. Its order is fixed before collection."""
    rows = []
    for sector in SECTORS:
        reference = None
        for country, (city, local) in MARKETS.items():
            for language in ("en", local):
                path = ROOT / "questions" / sector / f"{language}-{country}.yaml"
                bank = yaml.safe_load(path.read_text(encoding="utf-8"))
                expected = dict(sector=sector, city=city, version=VERSION,
                                market=country, language=language)
                require(all(bank.get(k) == v for k, v in expected.items()), str(path))
                require(bank["review"] in ("pending", "reviewed"), str(path))
                ids = {x["intent"] for x in bank["items"]}
                require(len(ids) == len(bank["items"]) == 5, str(path))
                if reference is None:
                    reference = ids
                require(reference == ids, f"Unmatched intents in {path}")
                for item in bank["items"]:
                    case = f"{sector}.{country}.{language}.{item['intent']}"
                    suffix = bank["source_request"].strip()
                    base = item["question"].strip()
                    require(base and suffix and suffix not in base, case)
                    for arm, prompt in (("A", base), ("B", base + " " + suffix)):
                        for wave in range(1, 4):
                            key = f"{case}.{arm}.{wave}"
                            rows.append(dict(**expected, case=case, arm=arm, wave=wave,
                                             id=key, prompt=prompt,
                                             prompt_sha256=digest(prompt.encode())))
    require(len({x["id"] for x in rows}) == 360, "Unexpected assignment count")
    require(len({x["prompt"] for x in rows}) == 120, "Duplicated wording")
    return sorted(rows, key=lambda x: (x["wave"], digest(x["id"].encode())))


def encode(rows):
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + chr(10)
                   for r in rows).encode("utf-8")


def check():
    rows = build()
    data = encode(rows)
    require(data == PLAN.read_bytes(), "Plan changed. Check the banks and version.")
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    require(manifest["pilot"]["sha256"] == digest(data), "Manifest digest mismatch")
    for p in manifest["protocols"]:
        require(digest((ROOT / "protocols" / (p["id"] + ".json")).read_bytes())
                == p["sha256"], p["id"])
    return rows


def citation_records(row):
    if "citation_observations" in row:
        return row["citation_observations"]
    return [observation(url) for url in row["citations"]]


def validate(rows, plan):
    """Allow explicit errors but no silent omissions, substitutions or mixed settings."""
    require(len(rows) == len(plan) and len(rows) > 0, "One row required per assignment")
    previous = None
    for r, p in zip(rows, plan):
        VALIDATOR.validate(r)
        require(r["id"] == p["id"] and r["prompt_sha256"] == p["prompt_sha256"],
                "Missing, duplicate, reordered or altered prompt: " + p["id"])
        require(r["session"] == rows[0]["session"], "Mixed collection settings")
        timestamp = datetime.fromisoformat(r["utc"])
        require(previous is None or timestamp >= previous, "Time moved backwards")
        previous = timestamp
        require(set(r["recommendations"]) <= set(r["mentions"]), "Unknown venue ID")
        records = citation_records(r)
        require([item["cited_url"] for item in records] == r["citations"],
                "Expected one observation per citation in original order")
        for item in records:
            validate_url(item)
        require(not re.search(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}|\b(?:sk-|ghp_)\w{10,}",
                              json.dumps(r, ensure_ascii=False)), "Review possible identifiers")
    return rows


def distance(pairs):
    return mean(a != b for a, b in pairs)


def summarise(rows, plan):
    """Compare cross-arm disagreement to the two within-arm disagreement rates."""
    validate(rows, plan)
    groups = defaultdict(lambda: defaultdict(list))
    for row, p in zip(rows, plan):
        groups[p["case"]][p["arm"]].append(row)
    report = []
    for case, arms in sorted(groups.items()):
        all_rows = arms["A"] + arms["B"]
        result = dict(case=case, errors=sum(r["status"] == "error" for r in all_rows),
                      refusals=sum(r["status"] == "refusal" for r in all_rows),
                      no_choice=sum(r["status"] == "answer" and not r["recommendations"]
                                    for r in all_rows))
        for arm, block in arms.items():
            valid = [r for r in block if r["status"] != "error"]
            result[arm] = dict(n=len(valid), links=sum(bool(r["citations"]) for r in valid),
                               mentions=sum(bool(r["mentions"]) for r in valid),
                               recommendations=sum(bool(r["recommendations"]) for r in valid),
                               supported=sum(r["accuracy"] == "supported" for r in valid))
        if all(r["recommendations"] for r in all_rows):
            a, b = ([r["recommendations"][0] for r in arms[k]] for k in ("A", "B"))
            within = mean(distance(itertools.combinations(x, 2)) for x in (a, b))
            across = distance(itertools.product(a, b))
            result.update(within=within, across=across, excess=across - within)
        report.append(result)
    values = [r["excess"] for r in report if "excess" in r]
    sensitivity = {}
    for intent in sorted({p["case"].split(".")[-1] for p in plan}):
        rest = [r["excess"] for r in report
                if "excess" in r and r["case"].split(".")[-1] != intent]
        sensitivity[intent] = mean(rest) if rest else None
    return dict(url_audit=counts(item for row in rows for item in citation_records(row)),
                complete_cases=len(values), total_cases=len(report),
                observed_range=[min(values), max(values)] if values else None,
                omit_one_intent=sensitivity,
                mean_excess=mean(values) if values else None, cases=report)


def read(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["check", "plan", "score"])
    cli.add_argument("file", nargs="?")
    args = cli.parse_args()
    if args.action == "plan":
        import sys
        sys.stdout.buffer.write(encode(build()))
    elif args.action == "check":
        print(f"{len(check())} assignments verified. SHA-256 {digest(PLAN.read_bytes())}")
    else:
        if not args.file:
            cli.error("score requires a completed JSONL collection")
        print(json.dumps(summarise(read(args.file), check()), indent=2))
