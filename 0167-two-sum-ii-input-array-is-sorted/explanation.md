# Two Sum II - Input Array Is Sorted

**Problem:** #167
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Two Pointer Approach**

The student implemented the two-pointer technique. Since the input array is already sorted, they placed one pointer at the beginning and another at the end of the array. They calculated the sum of the elements at both pointers. If the sum matches the target, they returned the 1-indexed positions. If the sum is less than the target, they moved the left pointer to the right to increase the sum. If the sum is greater than the target, they moved the right pointer to the left to decrease the sum.

## Step-by-step

1. Initialize left pointer l at index 0 and right pointer r at the last index of the numbers array.
2. Start a while loop that continues as long as l is less than r.
3. Calculate the sum s of the elements at numbers[l] and numbers[r].
4. Check if s equals the target. If it does, return the 1-based indices [l+1, r+1].
5. If s is less than the target, increment the left pointer l by 1 to get a larger sum.
6. If s is greater than the target, decrement the right pointer r by 1 to get a smaller sum.
7. Repeat the process until the pointers meet or the target is found.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Two Pointers
