# Max Consecutive Ones III

**Problem:** #1004
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Sliding Window**

The student implemented a sliding window algorithm to find the longest contiguous subarray containing only 1s, with at most k zeros flipped. It uses two pointers, left and right, to maintain a dynamic window and a counter to keep track of the number of zeros inside the current window.

## Step-by-step

1. Initialize left and right pointers to 0, a zero counter to 0, and maxlen to 0.
2. Iterate the right pointer through the array to expand the window.
3. If the element at the right pointer is 0, increment the zero counter.
4. If the zero counter exceeds k, increment the left pointer to shrink the window from the left until the zero counter is less than or equal to k again, decrementing the zero counter if the element leaving the window is 0.
5. Calculate the current window length and update maxlen with the maximum length found so far.
6. Increment the right pointer and repeat until the end of the array is reached, then return maxlen.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Two Pointers / Sliding Window
