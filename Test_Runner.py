#!/usr/bin/env python3

import os
from Signal_Untangling import SignalUntangler

def run_small_tests():
    """
    Run tests with n <= 30 (console output)
    """
    print("=" * 60)
    print("SMALL TEST CASES (n <= 30)")
    print("=" * 60)
    
    untangler = SignalUntangler()
    
    # test cases:
    test_cases = [
        ("100010101", "101", "0", True, "Example from assignment"),
        ("101101000", "101", "0", True, "Valid interweaving"),
        ("111", "1", "0", False, "No zeros for y"),
        ("000", "1", "0", False, "No ones for x"),
        ("10", "101", "0", False, "Too short"),
        ("", "101", "0", False, "Empty signal"),
        ("10101010", "10", "10", True, "Identical patterns"),
        ("abcabc", "abc", "abc", True, "Non-binary"),
    ]
    
    # run each test
    for i, (s, x, y, expected, desc) in enumerate(test_cases, 1):
        result, comps, ops = untangler.is_interweaving(s, x, y)
        status = "PASS" if result == expected else "FAIL"
        
        print(f"\nTest {i}: {desc}")
        print(f"  Input: s='{s}', x='{x}', y='{y}'")
        print(f"  Expected: {expected}, Got: {result} [{status}]")
        print(f"  Operations: {comps} comparisons, {ops} DP operations")

def run_large_tests():
    """
    Run tests with n > 30 (file output)
    """
    print("\n" + "=" * 60)
    print("LARGE TEST CASES (n > 30)")
    print("=" * 60)
    
    # create results directory
    os.makedirs("results", exist_ok=True)
    
    untangler = SignalUntangler()
    
    with open("results/large_test_results.txt", "w") as f:
        f.write("Large Test Results\n")
        f.write("=" * 60 + "\n\n")
        
        test_sizes = [50, 100, 200, 500, 1000]
        
        for n in test_sizes:
            # generating test data
            x = "10110"  
            y = "0011"   
            
            # build test signal
            s = ""
            pattern_length = len(x) + len(y)
            for i in range(n // pattern_length):
                s += x + y  
            s = s[:n]  
            
            # run and measure
            result, comps, ops = untangler.is_interweaving(s, x, y)
            
            # write to file
            f.write(f"Test n={n}\n")
            f.write(f"  Pattern x: {x}\n")
            f.write(f"  Pattern y: {y}\n")
            f.write(f"  Signal (first 50): {s[:50]}...\n")
            f.write(f"  Result: {result}\n")
            f.write(f"  Comparisons: {comps}\n")
            f.write(f"  DP Operations: {ops}\n")
            f.write(f"  Total: {comps + ops}\n")
            f.write("-" * 40 + "\n\n")
            
            print(f"  n={n}: Result={result}, Total ops={comps + ops}")
    
    print("\nResults saved to results/large_test_results.txt")

def performance_analysis():
    """
    checking complexity 
    """
    print("\n" + "=" * 60)
    print("PERFORMANCE ANALYSIS")
    print("=" * 60)
    
    untangler = SignalUntangler()
    
    sizes = [10, 20, 30, 50, 75, 100]
    
    # performance table
    print("\n| n   | Comparisons | DP Ops | Total   |")
    print("|-----|-------------|--------|---------|")
    
    for n in sizes:
        # fixed patterns for testing
        x = "101"  # m = 3
        y = "00"   # p = 2
        
        # make test signal
        s = ""
        for i in range(n // 5):
            s += x + y
        s = s[:n]
        
        result, comps, ops = untangler.is_interweaving(s, x, y)
        total = comps + ops
        
        print(f"| {n:3d} | {comps:11d} | {ops:6d} | {total:7d} |")

def main():
    """
    run all tests
    """
    print("\nSIGNAL UNTANGLING ALGORITHM - TEST SUITE")
    print("=" * 60)
    
    run_small_tests()      
    run_large_tests()      
    performance_analysis() 
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("\nNote: Check results/large_test_results.txt for detailed large test outputs")

if __name__ == "__main__":
    main()