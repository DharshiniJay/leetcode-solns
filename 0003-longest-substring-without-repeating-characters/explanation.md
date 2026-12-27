# Longest Substring Without Repeating Characters

**Problem:** #3
**Difficulty:** Medium
**Language:** Python

## Algorithm

**Sliding Window**

The student implemented the sliding window technique using a fixed-size array of 128 elements to track the ASCII values of characters currently inside the window. As the right pointer expands the window, if a repeating character is encountered, the left pointer advances and clears characters from the tracker until the duplicate is removed.

## Step-by-step

1. Initialize an array of size 128 with zeros to act as a frequency tracker for ASCII characters.
2. Initialize the left pointer at index 0 and the maximum length variable at 0.
3. Iterate through the string with a right pointer from the beginning to the end.
4. While the character at the right pointer has already been visited (marked as 1), mark the character at the left pointer as 0 and increment the left pointer.
5. Mark the character at the right pointer as 1 in the visited array.
6. Calculate the current window length as (right - left + 1) and update max_len if this length is greater.
7. Return max_len after the loop completes.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

Sliding Window
