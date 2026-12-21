# Performance Diagnosis Prompt Template

**Category**: Debugging
**Role**: Performance engineer
**Task**: Find the bottleneck that makes the code slow or memory-hungry and propose an optimized version with the same results.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [INPUT_SIZE], [OBSERVED_TIME_OR_PROFILER_OUTPUT]
**Expected Output**: The bottleneck, Big-O before and after, optimized code, and a short benchmark snippet to prove the speed-up.

## Prompt
```
This [LANGUAGE] code is too slow for inputs of size [INPUT_SIZE].
Observed: [OBSERVED_TIME_OR_PROFILER_OUTPUT]

[CODE_BLOCK]

1. Identify the bottleneck (line + reason).
2. State time and space complexity before and after.
3. Give optimized code that returns identical results.
4. Give a benchmark snippet comparing both versions.
```
