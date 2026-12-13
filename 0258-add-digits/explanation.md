# Add Digits

**Problem:** #258
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Iterative Digit Summation**

The student implemented an iterative approach that repeatedly calculates the sum of the digits of the number until the result is a single digit (less than 10). It uses a nested loop structure where the outer loop continues as long as the number is 10 or greater, and the inner loop extracts each digit using modulo and division operators to accumulate their sum.

## Step-by-step

1. Check if the number is greater than or equal to 10.
2. Initialize a sum variable to zero.
3. Extract the last digit of the number using the modulo operator.
4. Add the extracted digit to the sum.
5. Remove the last digit from the number using integer division.
6. Repeat the inner loop until all digits of the number are processed.
7. Assign the accumulated sum back to the number variable.
8. Repeat the outer loop if the new number is still 10 or greater, otherwise return the single-digit number.

## Time Complexity

**O(log10(n) * log10(n)) in the worst case, or practically O(log n) since the number of digits decreases logarithmically with each outer loop iteration.**

## Space Complexity

**O(1)**

## Key Concept

Math and Digit Manipulation
