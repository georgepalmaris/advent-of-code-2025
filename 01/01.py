#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1
"""

import sys
from pathlib import Path

INITIAL_DIAL_POSITION = 50


def parse_input(input_text: str) -> list[tuple[str, int]]:
    """Parse the input text and return the processed data."""
    lines = input_text.strip().split('\n')
    
    # Convert each line into a tuple of (direction, amount)
    instructions = [(instruction[0], int(instruction[1:])) for instruction in lines]

    return instructions


def part1(instructions: list[tuple[str, int]]) -> int:
    """Solve part 1 of the puzzle."""
    """Each time the rotation ends at zero, count it."""

    position = INITIAL_DIAL_POSITION
    times_at_zero = 0

    for (direction, amount) in instructions:
        if direction == 'L':
            position = (position - amount) % 100
        elif direction == 'R':
            position = (position + amount) % 100

        if position == 0:
            times_at_zero += 1

    return times_at_zero


def part2(instructions: list[tuple[str, int]]) -> int:
    """Solve part 2 of the puzzle."""
    """Each time the rotation passes zero, count it."""

    position = INITIAL_DIAL_POSITION
    times_at_zero = 0

    for (direction, amount) in instructions:
        for _ in range(amount):
            if direction == 'L':
                position = (position - 1) % 100
            elif direction == 'R':
                position = (position + 1) % 100
                
            if position == 0:
                times_at_zero += 1

    return times_at_zero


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