# Replace All Digits with Characters

**Problem:** #1844
**Difficulty:** Easy
**Language:** Python

## Algorithm

**Linear Scan and Character Mapping**

The student implemented a solution that converts the input string into a list of characters to allow in-place modification. It then loops through the list starting from index 1. Whenever it encounters a digit at an odd index, it looks at the preceding character, finds its index in the alphabet string, adds the numeric value of the digit to that index to shift it forward, and replaces the digit with the new character. Finally, it joins the list back into a string and returns it.

## Step-by-step

1. Define a string containing the lowercase English alphabet from 'a' to 'z'.
2. Convert the input string into a mutable list of characters.
3. Loop through the list starting from index 1 up to the end of the list.
4. Check if the current character at index i is a digit.
5. If it is a digit, take the previous character and find its position in the alphabet string.
6. Add the integer value of the digit to the character's alphabet index to calculate the shifted position.
7. Replace the digit at index i with the new character from the alphabet string at the shifted position.
8. Join the list of characters back into a single string and return it.

## Time Complexity

**O(N)**

## Space Complexity

**O(N)**

## Key Concept

String Manipulation
