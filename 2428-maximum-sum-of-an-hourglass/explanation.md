# Maximum Sum of an Hourglass

**Problem:** #2428
**Difficulty:** Medium
**Language:** Java

## Algorithm

**Brute Force Grid Traversal**

The student implemented a straightforward brute force approach to find the maximum sum of an hourglass shape within a 2D grid. The code iterates through all possible top-left corners of a 3x3 subgrid that can form an hourglass, calculates the sum of the 7 specific cells that make up the hourglass, and keeps track of the maximum sum found.

## Step-by-step

1. Determine the number of rows (r) and columns (c) in the grid.
2. Initialize the maximum sum variable 'max' to -1.
3. Loop through each possible row index 'i' from 0 up to r - 3 to ensure a 3x3 hourglass can fit vertically.
4. Loop through each possible column index 'j' from 0 up to c - 3 to ensure a 3x3 hourglass can fit horizontally.
5. Calculate the hourglass sum by adding the top row (3 elements), the middle element, and the bottom row (3 elements) relative to the current top-left position (i, j).
6. Compare the calculated sum with the current 'max' value and update 'max' if the sum is strictly greater.
7. After checking all possible hourglass positions, return the final 'max' value.

## Time Complexity

**O(R * C) where R is the number of rows and C is the number of columns in the grid.**

## Space Complexity

**O(1) because only a few primitive variables are used for tracking sums and indices, requiring constant extra space.**

## Key Concept

2D Array Iteration
