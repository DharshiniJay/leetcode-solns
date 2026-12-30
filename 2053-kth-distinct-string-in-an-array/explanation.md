# Kth Distinct String in an Array

**Problem:** #2053
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Frequency Counting and Filtering**

The student implemented a two-pronged approach. First, they check if all elements in the array are unique by comparing the length of a set to the length of the array. If all are unique, the k-th element is returned immediately. If there are duplicates, they count the frequency of each element using nested loops. Then, they iterate through the frequency list to find the k-th element that appears exactly once.

## Step-by-step

1. Convert the array into a set to check if all elements are unique.
2. If the set length equals the array length, iterate through the array and return the element at index k-1 if k is within bounds.
3. If duplicates exist, initialize an empty list to store the frequencies of each element.
4. Use nested loops to count how many times each element appears in the array and append the count to the frequency list.
5. Initialize a counter to track the number of distinct elements found so far.
6. Iterate through the frequency list, incrementing the counter when a frequency of 1 is encountered.
7. Return the element from the original array when the distinct counter matches k, or an empty string if no such element exists.

## Time Complexity

**O(N^2)**

## Space Complexity

**O(N)**

## Key Concept

Hash Set and Nested Iteration
