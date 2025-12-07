#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1
"""

import sys
from pathlib import Path

INITIAL_DIAL_POSITION = 50


def parse_input(input_text: str) -> list[list[int]]:
    """Parse the input text and return the processed data."""
    ranges = input_text.strip().split(',')

    sequences = []
    
    # convert each range into a list of integers
    for r in ranges:
        start, end = map(int, r.split('-'))
        sequence = list(range(start, end + 1))
        sequences.append(sequence)

    return sequences


def part1(sequences: list[list[int]]) -> int:
    """Solve part 1 of the puzzle."""
    """For each sequence, detect invalid product IDs and sum them."""
    """In this case an invalid product ID is one that has a repeating pattern twice in the sequence."""

    invalid_sum = 0

    for seq in sequences:
        for id in seq:
            repeated_pattern: bool = has_repeating_pattern_twice(id)
            if repeated_pattern:
                invalid_sum += id
                print(f"Invalid ID detected: {id}")

    return invalid_sum


def part2(sequences: list[list[int]]) -> int:
    """Solve part 2 of the puzzle."""
    """For each sequence, detect invalid product IDs and sum them."""
    """In this case an invalid product ID is one that has a repeating pattern any number of times in the sequence."""

    invalid_sum = 0

    for seq in sequences:
        for id in seq:
            repeated_pattern: bool = has_repeating_pattern(id)
            if repeated_pattern:
                invalid_sum += id
                print(f"Invalid ID detected: {id}")

    return invalid_sum

def has_repeating_pattern(num) -> bool:
    s = str(num)
    n = len(s)
    
    # Check for patterns of length 1 to n//2
    for pattern_len in range(1, n // 2 + 1):
        if n % pattern_len == 0:  # Only check if pattern could repeat evenly
            pattern = s[:pattern_len]
            if pattern * (n // pattern_len) == s:
                return True
            
    return False

def has_repeating_pattern_twice(num) -> bool:
    s = str(num)
    n = len(s)
    
    # Check for patterns of length 1 to n//2
    for pattern_len in range(1, n // 2 + 1):
        if n == pattern_len * 2:  # Only check if pattern length * 2 equals total length
            pattern = s[:pattern_len]
            if pattern * 2 == s:
                return True
            
    return False


def main():
    """Main function to run the solution."""
    # Default to reading from input.txt in the same directory
    input_file = Path(__file__).parent / "inputs/input.txt"
    
    # Allow specifying a different input file as command line argument
    if len(sys.argv) > 1:
        input_file = Path(sys.argv[1])
    
    # Check if input file exists
    if not input_file.exists():
        print(f"Error: Input file '{input_file}' not found.")
        print("Please create an input.txt file or specify a different input file.")
        sys.exit(1)
    
    # Read and parse input
    try:
        with open(input_file, 'r') as f:
            input_text = f.read()
    except Exception as e:
        print(f"Error reading input file: {e}")
        sys.exit(1)
    
    instructions = parse_input(input_text)
    
    # Solve and print results
    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")

if __name__ == "__main__":
    main()