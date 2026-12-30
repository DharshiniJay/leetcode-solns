# Two Sum II - Input Array Is Sorted

**Problem:** #167
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Two-Pointer Approach**

The student implemented the two-pointer technique to find two numbers in a sorted array that add up to a specific target. By placing one pointer at the beginning and the other at the end of the array, the algorithm checks their sum. If the sum matches the target, it returns the 1-based indices. If the sum is too small, the left pointer moves right to increase the sum. If the sum is too large, the right pointer moves left to decrease the sum.

## Step-by-step

1. Initialize two pointers, l at the beginning (index 0) and r at the end (index len(numbers) - 1) of the array.
2. Enter a while loop that continues as long as the left pointer is less than the right pointer.
3. Calculate the sum s of the elements at the left and right pointers.
4. Check if the sum s is equal to the target. If it is, return the 1-based indices [l + 1, r + 1].
5. If the sum s is less than the target, increment the left pointer l by 1 to get a larger sum.
6. If the sum s is greater than the target, decrement the right pointer r by 1 to get a smaller sum.

## Time Complexity

**O(n)**

## Space Complexity

**O(1)**

## Key Concept

Two Pointers
