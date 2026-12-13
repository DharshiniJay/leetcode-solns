# Missing Number

**Problem:** #268
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Brute Force Search**

The student implemented a straightforward brute-force approach to find the missing number. They iterate through every possible number from 0 up to the length of the list. For each number, they scan through the entire input list to check if that number exists. As soon as they find a number from the range that is not present in the list, they return it.

## Step-by-step

1. Calculate the length of the input list nums and store it in variable l.
2. Start an outer loop for each number i from 0 up to l.
3. Initialize a flag variable to 0 to track whether the current number i is found in the list.
4. Start an inner loop to iterate through each element j in the nums list.
5. Check if the current number i is equal to the list element j. If it is, set the flag to 1 and break out of the inner loop.
6. After the inner loop finishes, check if the flag is still 0. If it is, it means the number i was never found in the list, so immediately return i as the missing number.

## Time Complexity

**O(n^2)**

## Space Complexity

**O(1)**

## Key Concept

Linear Search
