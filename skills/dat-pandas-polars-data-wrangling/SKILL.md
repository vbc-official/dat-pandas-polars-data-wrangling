---
name: dat-pandas-polars-data-wrangling
description: >-
  Use when: Cleaning, joining, reshaping, or aggregating datasets ranging from thousands to tens of millions of rows. Designs reproducible, memory-efficient data transformation pipelines in Polars (lazy expressions) and Pandas (vectorized operations), avoiding row-by-row loops and silent type coercion bugs. Produces: Clean, modular Polars or Pandas script with explicit input schema definitions. | Kích hoạt khi cần: Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas - Thiết kế pipeline biến đổi dữ liệu tối ưu bộ nhớ và tái lập được bằng biểu thức lazy của Polars và phép toán vector của Pandas, tránh vòng lặp từng dòng và lỗi ép kiểu ngầm..
---

# High-Speed Data Cleaning and Transformation with Polars and Pandas (Làm sạch và biến đổi dữ liệu tốc độ cao với Polars và Pandas)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-pandas-polars-data-wrangling`
> **VI Summary:** Thiết kế pipeline biến đổi dữ liệu tối ưu bộ nhớ và tái lập được bằng biểu thức lazy của Polars và phép toán vector của Pandas, tránh vòng lặp từng dòng và lỗi ép kiểu ngầm.

## 1. When to Use / Khi nào kích hoạt
- Cleaning, joining, reshaping, or aggregating datasets ranging from thousands to tens of millions of rows.
- Migrating slow Pandas apply/iterrows scripts into vectorized Pandas or lazy Polars pipelines.
- Standardizing messy multi-file CSV or Parquet ingestion into typed, validated analytical tables.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Never iterate row-by-row (.iterrows(), .apply(axis=1)) when vectorized column expressions or Polars expressions exist.
- Use Polars LazyFrame (scan_csv / scan_parquet) with predicate and projection pushdown for datasets larger than memory or multi-file joins.
- Declare explicit schemas and enforce join cardinality assertions so many-to-many joins never silently inflate metrics.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Input Sources** | File paths (CSV, Parquet, JSON) or DataFrame schemas and approximate row counts. |
| **Target Engine** | Polars (preferred for speed/memory) or Pandas (if downstream library requires it). |
| **Transformation Spec** | Required filters, joins, window functions, pivots, and derived columns. |
| **Output Contract** | Expected column names, dtypes, nullability, and output format (Parquet/CSV). |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Join Guard: in left join A -> B, assert len(joined) == len(A) when B is a dimension table.
- Polars Lazy Rule: build the full expression graph on LazyFrame and call .collect() once at the end.
- Avoid Pandas SettingWithCopyWarning by always using .loc[mask, col] = val or .assign().

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using .apply(lambda row: ..., axis=1) on 1M+ rows, causing 100x slower execution.
- [!] Joining on keys with trailing spaces or null values (in SQL/Pandas/Polars null-join behavior differs by setting).
- [!] Forgetting to sort before lag/lead or rolling window calculations.

### Verification Checklist
- [ ] Clean, modular Polars or Pandas script with explicit input schema definitions.
- [ ] Pre-join uniqueness and post-join row-count assertions.
- [ ] Vectorized transformation pipeline free of Python row loops.
- [ ] Typed Parquet or validated CSV output with summary row/null check logs.
