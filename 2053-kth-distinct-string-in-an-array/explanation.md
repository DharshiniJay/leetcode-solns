# Kth Distinct String in an Array

**Problem:** #2053
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Frequency Counting and Filtering**

The student implemented a two-part approach. First, it checks if all elements in the array are unique by comparing the length of the list to the length of a set created from it. If they are all unique, it returns the k-th element directly. If there are duplicates, it uses nested loops to count the frequency of every element in the array, stores those counts in a new list, and then iterates through the counts to find the k-th element that has a frequency of exactly one.

## Step-by-step

1. Convert the input list 'arr' into a set 's' to remove duplicates and check its length.
2. If the length of the set equals the length of the list, all elements are distinct. Return the element at index k-1.
3. If there are duplicates, create an empty list 'z' to store frequencies.
4. Loop through each element 'i' in 'arr' and use a nested loop to count how many times 'i' appears in 'arr'.
5. Append the counted frequency to the list 'z'.
6. Initialize a counter 'p' to zero and iterate through the frequency list 'z'.
7. If a frequency is 1, increment 'p'.
8. When 'p' equals 'k', return the corresponding element from 'arr'.
9. If no such element is found after checking all elements, return an empty string.

## Time Complexity

**O(N^2)**

## Space Complexity

**O(N)**

## Key Concept

Frequency Counting
