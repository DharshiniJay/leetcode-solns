# Replace Elements with Greatest Element on Right Side

**Problem:** #1299
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Reverse Iteration with Running Maximum**

The student implemented an efficient right-to-left traversal. By starting from the end of the array, we can keep track of the maximum value seen so far on the right. At each step, we update the current element with this maximum value and then update the maximum value if the current element is larger.

## Step-by-step

1. Initialize a variable named right with a value of -1 to represent the greatest element on the right of the last element.
2. Loop through the array starting from the last index down to the first index using a reverse range.
3. Store the current element of the array in a temporary variable.
4. Replace the current element in the array with the current value of the right variable.
5. Compare the original current element with the right variable. If it is greater, update the right variable to this current element.
6. Return the modified array after the loop completes.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Array Traversal
