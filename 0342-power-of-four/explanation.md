# Power of Four

**Problem:** #342
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Iterative Division**

The student implemented a straightforward loop that repeatedly checks if the number is divisible by 4. If it is, the number is divided by 4. This process continues until the number is no longer divisible by 4. Finally, the code checks if the remaining number is equal to 1, which confirms if the original number was a power of four.

## Step-by-step

1. Check if the input number n is less than or equal to 0. If so, return False since powers of four must be positive.
2. Enter a while loop that runs as long as n is divisible by 4 without a remainder (n % 4 == 0).
3. Inside the loop, divide n by 4 and update its value.
4. After the loop finishes, check if the remaining value of n is exactly 1.
5. Return True if n equals 1, otherwise return False.

## Time Complexity

**O(log4(n))**

## Space Complexity

**O(1)**

## Key Concept

Iteration
