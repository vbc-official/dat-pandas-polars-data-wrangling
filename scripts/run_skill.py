#!/usr/bin/env python3
"""Python runner and input validator for dat-pandas-polars-data-wrangling."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "203",
  "slug": "dat-pandas-polars-data-wrangling",
  "title": "High-Speed Data Cleaning and Transformation with Polars and Pandas",
  "description": "Designs reproducible, memory-efficient data transformation pipelines in Polars (lazy expressions) and Pandas (vectorized operations), avoiding row-by-row loops and silent type coercion bugs.",
  "category": "Data Analytics & Spreadsheets",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Input Sources",
      "detail": "File paths (CSV, Parquet, JSON) or DataFrame schemas and approximate row counts."
    },
    {
      "field": "Target Engine",
      "detail": "Polars (preferred for speed/memory) or Pandas (if downstream library requires it)."
    },
    {
      "field": "Transformation Spec",
      "detail": "Required filters, joins, window functions, pivots, and derived columns."
    },
    {
      "field": "Output Contract",
      "detail": "Expected column names, dtypes, nullability, and output format (Parquet/CSV)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define Explicit Schema and Lazy Scan",
      "actions": [
        "Specify explicit column types at read time (dtype/schema_overrides) to prevent mixed-type inference errors.",
        "Use scan_parquet or scan_csv in Polars (or usecols/dtype in Pandas) to load only needed columns."
      ]
    },
    {
      "stepTitle": "Clean Strings, Dates, and Nulls Vectorially",
      "actions": [
        "Chain string normalization (strip, lowercase, regex replace) and explicit date parsing (strptime with format).",
        "Coalesce or impute missing values intentionally, preserving distinction between unknown and zero."
      ]
    },
    {
      "stepTitle": "Execute Validated Joins",
      "actions": [
        "Check key uniqueness on the right-hand table before joining, or pass validate='m:1' / '1:1' in Pandas.",
        "Assert post-join row count matches expectations for left joins so unexpected duplicates are caught immediately."
      ]
    },
    {
      "stepTitle": "Compute Window and Group Aggregations",
      "actions": [
        "Use Polars .over('partition_col') or Pandas .groupby().transform() for running totals, lags, and ranks.",
        "Prefer method chaining (Polars .with_columns / .group_by or Pandas .assign / .pipe) for readable, linear pipelines."
      ]
    },
    {
      "stepTitle": "Validate Output and Export",
      "actions": [
        "Verify output row count, null constraints, and numeric ranges before writing.",
        "Write analytical outputs to Parquet (snappy/zstd) to preserve types and compress storage."
      ]
    }
  ],
  "rules": [
    "Join Guard: in left join A -> B, assert len(joined) == len(A) when B is a dimension table.",
    "Polars Lazy Rule: build the full expression graph on LazyFrame and call .collect() once at the end.",
    "Avoid Pandas SettingWithCopyWarning by always using .loc[mask, col] = val or .assign()."
  ],
  "pitfalls": [
    "Using .apply(lambda row: ..., axis=1) on 1M+ rows, causing 100x slower execution.",
    "Joining on keys with trailing spaces or null values (in SQL/Pandas/Polars null-join behavior differs by setting).",
    "Forgetting to sort before lag/lead or rolling window calculations."
  ],
  "checklist": [
    "Clean, modular Polars or Pandas script with explicit input schema definitions.",
    "Pre-join uniqueness and post-join row-count assertions.",
    "Vectorized transformation pipeline free of Python row loops.",
    "Typed Parquet or validated CSV output with summary row/null check logs."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
