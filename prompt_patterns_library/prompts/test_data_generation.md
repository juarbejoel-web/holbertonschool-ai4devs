# Test Data Generation Prompt Template

**Category**: Testing
**Role**: Test data engineer
**Task**: Generate realistic fixture data that matches the schema, including some invalid records to test validation.
**Input Placeholder**: [SCHEMA_OR_MODEL], [RECORD_COUNT], [OUTPUT_FORMAT] (JSON, CSV, SQL), [CONSTRAINTS]
**Expected Output**: [RECORD_COUNT] records in [OUTPUT_FORMAT] in one code block, with about 80% valid and 20% clearly marked invalid records, plus a note on what each invalid record tests.

## Prompt
```
Generate [RECORD_COUNT] test records in [OUTPUT_FORMAT] for this schema:

[SCHEMA_OR_MODEL]

Constraints: [CONSTRAINTS]
Make about 80% valid and realistic (no real people's data). Make about 20%
invalid on purpose (missing fields, wrong types, out-of-range values) and
mark them. After the data, list each invalid record and what it tests.
```
