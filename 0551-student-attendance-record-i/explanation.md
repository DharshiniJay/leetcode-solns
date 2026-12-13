# Student Attendance Record I

**Problem:** #551
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Linear Scan and Counting**

The student counts the total number of 'A' (Absent) characters and 'L' (Late) characters across the entire string. Then, they check if any sequence of three consecutive characters contains 'LLL'. Finally, they return True if the total number of absences is strictly less than 2 and the consecutive late check passes, otherwise False.

## Step-by-step

1. Initialize counters 'a' and 'l' to zero.
2. Loop through each character in the string 's' to count total 'A' and 'L' occurrences.
3. Loop through the string indices from 0 up to length of 's' minus 2 to check for three consecutive 'L' characters.
4. If three consecutive 'L' characters are found, immediately return False.
5. Check if the total count of 'A' is less than 2. If true, return True, otherwise return False.

## Time Complexity

**O(N)**

## Space Complexity

**O(1)**

## Key Concept

String Traversal
