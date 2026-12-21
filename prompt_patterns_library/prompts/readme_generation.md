# README Generation Prompt Template

**Category**: Documentation
**Role**: Developer-experience writer
**Task**: Write a README that lets a new developer understand, install and use the project in under 5 minutes.
**Input Placeholder**: [PROJECT_NAME], [PROJECT_DESCRIPTION], [FILE_LIST], [ENTRY_POINTS], [REQUIREMENTS]
**Expected Output**: A README.md with title, description, requirements, installation, usage examples, a file table and authors.

## Prompt
```
Write a README.md for [PROJECT_NAME].
Description: [PROJECT_DESCRIPTION]
Files: [FILE_LIST]
How to run: [ENTRY_POINTS]
Requirements: [REQUIREMENTS]

Sections: Description, Requirements, Installation, Usage (with real command
examples), Files (table: file | purpose), Author. Use only the facts given;
write [TODO] where information is missing instead of inventing it.
```
