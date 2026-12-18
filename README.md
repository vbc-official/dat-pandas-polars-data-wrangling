# High-Speed Data Cleaning and Transformation with Polars and Pandas (Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas)

> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-pandas-polars-data-wrangling` | **License:** MIT

- **EN:** Designs reproducible, memory-efficient data transformation pipelines in Polars (lazy expressions) and Pandas (vectorized operations), avoiding row-by-row loops and silent type coercion bugs.
- **VI:** **Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas** - Thiết kế pipeline biến đổi dữ liệu tối ưu bộ nhớ và tái lập được bằng biểu thức lazy của Polars và phép toán vector của Pandas, tránh vòng lặp từng dòng và lỗi ép kiểu ngầm.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **High-Speed Data Cleaning and Transformation with Polars and Pandas** (**Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Cleaning, joining, reshaping, or aggregating datasets ranging from thousands to tens of millions of rows.
- Migrating slow Pandas apply/iterrows scripts into vectorized Pandas or lazy Polars pipelines.
- Standardizing messy multi-file CSV or Parquet ingestion into typed, validated analytical tables.

**Sample Prompts (EN / VI):**
- *"Use `dat-pandas-polars-data-wrangling` to execute High-Speed Data Cleaning and Transformation with Polars and Pandas for my current project."*
- *"Áp dụng skill `dat-pandas-polars-data-wrangling` (Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for High-Speed Data Cleaning and Transformation with Polars and Pandas."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Never iterate row-by-row (.iterrows(), .apply(axis=1)) when vectorized column expressions or Polars expressions exist.
- Use Polars LazyFrame (scan_csv / scan_parquet) with predicate and projection pushdown for datasets larger than memory or multi-file joins.
- Declare explicit schemas and enforce join cardinality assertions so many-to-many joins never silently inflate metrics.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Input Sources** | File paths (CSV, Parquet, JSON) or DataFrame schemas and approximate row counts. |
| **Target Engine** | Polars (preferred for speed/memory) or Pandas (if downstream library requires it). |
| **Transformation Spec** | Required filters, joins, window functions, pivots, and derived columns. |
| **Output Contract** | Expected column names, dtypes, nullability, and output format (Parquet/CSV). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Input Sources": "<File paths (CSV, Parquet, JSON) or DataFrame sch>",
  "Target Engine": "<Polars (preferred for speed/memory) or Pandas (i>",
  "Transformation Spec": "<Required filters, joins, window functions, pivot>",
  "Output Contract": "<Expected column names, dtypes, nullability, and >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define Explicit Schema and Lazy Scan
  - Specify explicit column types at read time (dtype/schema_overrides) to prevent mixed-type inference errors.
  - Use scan_parquet or scan_csv in Polars (or usecols/dtype in Pandas) to load only needed columns.

### Step 2: Clean Strings, Dates, and Nulls Vectorially
  - Chain string normalization (strip, lowercase, regex replace) and explicit date parsing (strptime with format).
  - Coalesce or impute missing values intentionally, preserving distinction between unknown and zero.

### Step 3: Execute Validated Joins
  - Check key uniqueness on the right-hand table before joining, or pass validate='m:1' / '1:1' in Pandas.
  - Assert post-join row count matches expectations for left joins so unexpected duplicates are caught immediately.

### Step 4: Compute Window and Group Aggregations
  - Use Polars .over('partition_col') or Pandas .groupby().transform() for running totals, lags, and ranks.
  - Prefer method chaining (Polars .with_columns / .group_by or Pandas .assign / .pipe) for readable, linear pipelines.

### Step 5: Validate Output and Export
  - Verify output row count, null constraints, and numeric ranges before writing.
  - Write analytical outputs to Parquet (snappy/zstd) to preserve types and compress storage.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Join Guard: in left join A -> B, assert len(joined) == len(A) when B is a dimension table.
- Polars Lazy Rule: build the full expression graph on LazyFrame and call .collect() once at the end.
- Avoid Pandas SettingWithCopyWarning by always using .loc[mask, col] = val or .assign().

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using .apply(lambda row: ..., axis=1) on 1M+ rows, causing 100x slower execution.
- [!] Joining on keys with trailing spaces or null values (in SQL/Pandas/Polars null-join behavior differs by setting).
- [!] Forgetting to sort before lag/lead or rolling window calculations.

### Verification Checklist
- [ ] Clean, modular Polars or Pandas script with explicit input schema definitions.
- [ ] Pre-join uniqueness and post-join row-count assertions.
- [ ] Vectorized transformation pipeline free of Python row loops.
- [ ] Typed Parquet or validated CSV output with summary row/null check logs.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/dat-pandas-polars-data-wrangling.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\dat-pandas-polars-data-wrangling` (Windows) or `~/.gemini/config/plugins/dat-pandas-polars-data-wrangling` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/dat-pandas-polars-data-wrangling/` into `.agents/skills/dat-pandas-polars-data-wrangling` or `.claude/skills/dat-pandas-polars-data-wrangling`.

### Repository Layout / Cấu trúc tệp
```text
dat-pandas-polars-data-wrangling/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/dat-pandas-polars-data-wrangling/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
