# Max Consecutive Ones

**Problem:** #485
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Sliding Window**

The student implemented a sliding window algorithm to find the maximum number of consecutive ones in the given array. They maintain a window defined by left and right pointers. The right pointer expands the window by iterating through the array. If a zero is encountered, a zero counter increases. If the zero counter becomes greater than zero, the left pointer is advanced to shrink the window until the zero count returns to zero. The maximum length of the valid window without any zeros is tracked throughout the process.

## Step-by-step

1. Initialize four variables: left pointer l, right pointer r, maxlen to store the maximum consecutive ones, and c to count zeros, all set to 0.
2. Start a while loop that continues as long as the right pointer r is less than the length of the nums array.
3. Check if the element at the right pointer nums[r] is 0. If it is, increment the zero counter c.
4. Enter a nested while loop that runs while the zero counter c is greater than 0.
5. Inside the inner loop, check if the element at the left pointer nums[l] is 0. If it is, decrement the zero counter c.
6. Increment the left pointer l to shrink the window.
7. After adjusting the window, calculate the current valid window length as r - l + 1 and update maxlen with the maximum value between the current maxlen and this length.
8. Increment the right pointer r to expand the window for the next iteration.
9. Return the maxlen after the right pointer reaches the end of the array.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Two Pointers / Sliding Window
