# Power of Three

**Problem:** #326
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Iterative Division**

The student implemented a solution that repeatedly divides the given number n by 3 as long as it is divisible by 3. If n eventually reduces to 1, then it is a power of three. If it reduces to any other number, it is not. It also handles edge cases like numbers less than or equal to zero by immediately returning false.

## Step-by-step

1. Check if n is less than or equal to 0. If it is, return False immediately.
2. Enter a while loop that continues as long as n is divisible by 3 (n % 3 == 0).
3. Inside the loop, divide n by 3 using integer division and update n.
4. After the loop finishes, check if the remaining value of n is equal to 1.
5. Return True if n equals 1, otherwise return False.

## Time Complexity

**O(log3(n))**

## Space Complexity

**O(1)**

## Key Concept

Math and Iteration
