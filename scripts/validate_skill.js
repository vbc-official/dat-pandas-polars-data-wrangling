#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
