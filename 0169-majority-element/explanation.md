# Majority Element

**Problem:** #169
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Frequency Counting using Set and Count Method**

The student finds the length of the list, divides it by two to determine the majority threshold, and then creates a set of unique numbers from the input list. They then loop through each unique number, count how many times it appears in the original list using the built-in count method, and check if that count is strictly greater than the threshold. If it is, they return that number.

## Step-by-step

1. Calculate the total length of the nums list and store it in variable l.
2. Divide l by 2 using integer division to find the majority threshold and store it in variable a.
3. Convert the nums list into a set to get all unique numbers and store it in variable b.
4. Iterate through each unique element i in the set b.
5. Count the occurrences of element i in the original nums list using the count method and store it in variable c.
6. Check if c is greater than a. If it is, return i and terminate the function.

## Time Complexity

**O(N^2)**

## Space Complexity

**O(N)**

## Key Concept

Hash Set and Frequency Counting
