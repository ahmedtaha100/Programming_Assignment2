# Programming Assignment 2 - Signal Untangling

## Overview
My implementation of the signal untangling algorithm. The goal is to figure out if a received signal is an interweaving of repetitions from two known ship patterns. I used dynamic programming to solve this efficiently.

## Files
- `Signal_Untangling.py` - Main algorithm using DP
- `Test_Runner.py` - Test suite with performance analysis
- `run_tests.sh` - Bash script to run everything (for Linux/Mac)
- `results/` - Directory where large test outputs get saved

## How to Run

### Quick Start
```bash
python3 Test_Runner.py
```

### Using the bash script (Linux/Mac)
```bash
chmod +x run_tests.sh
./run_tests.sh
```

### Test a specific case
```python
from Signal_Untangling import SignalUntangler

untangler = SignalUntangler()
result, comps, ops = untangler.is_interweaving("100010101", "101", "0")
print(f"Result: {result}")
print(f"Operations: {comps} comparisons, {ops} DP operations")
```

## Algorithm Details
- **Approach:** Dynamic Programming with 5-tuple state tracking
- **Time Complexity:** O(n² × m × p) worst case
- **Space Complexity:** O(n × m × p) - using a dict to save memory

## Test Output
- Small tests (n ≤ 30): Prints to console
- Large tests (n > 30): Saved to `results/large_test_results.txt`

## Example Results
Running the test suite shows:
```
Test 1: Example from assignment
  Input: s='100010101', x='101', y='0'
  Expected: True, Got: True [PASS]
  Operations: 26 comparisons, 16 DP operations
```

## Notes
- Counts operations instead of CPU time for accurate complexity analysis
- Handles edge cases like empty signals and too-short inputs
- Works with any string patterns, not just binary