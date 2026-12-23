# Minimum Average Difference

**Problem:** #2256
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Prefix Sum**

The student implemented a prefix sum approach to efficiently calculate the average difference at each index without repeatedly summing sub-arrays. By maintaining a running sum (b) from the left and subtracting it from the total sum for the right side, the algorithm avoids nested loops and computes the answer in linear time.

## Step-by-step

1. Calculate the total sum of all elements in the input list and find the length of the list.
2. Initialize variables to keep track of the minimum difference found so far and the index that achieves this minimum.
3. Iterate through each index of the array from beginning to end.
4. Add the current element to the running left sum and calculate the integer average of the left part.
5. Calculate the right sum by subtracting the left sum from the total sum, and compute its integer average (handling the last element specially where the right side is 0).
6. Compute the absolute difference between the left and right averages.
7. Update the minimum difference and the best index if the current difference is strictly smaller than the recorded minimum.
8. Return the index that yielded the minimum average difference after checking all positions.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Prefix Sum
