# Maximum Points You Can Obtain from Cards

**Problem:** #1423
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Sliding Window / Prefix and Suffix Sums**

The student implemented a sliding window approach that starts by taking the first k elements from the left side of the cardPoints array. Then, in a loop, it progressively removes one card from the left sum and adds one card from the right side, keeping track of the maximum points obtained.

## Step-by-step

1. Calculate the sum of the first k elements from the left of the array and store it as lsum.
2. Initialize maxsum to this initial lsum.
3. Initialize ridx to point to the last element of the cardPoints array.
4. Loop backwards from index k-1 down to 0.
5. In each iteration, subtract the card at the current left index from lsum, add the card at ridx to rsum, and decrement ridx.
6. Update maxsum with the maximum of its current value and the sum of lsum and rsum.
7. Return maxsum after the loop finishes.

## Time Complexity

**O(k)**

## Space Complexity

**O(1)**

## Key Concept

Two Pointers / Sliding Window
