# filename: 05_Lists_Investigate_1.py
"""
Activity: Investigate the Code

1.  Run this code and observe the output at each step.
2.  Answer the questions below in comments.

Questions:
1. What does the `sort()` method do to the `numbers` list? Does it create a new list or change the original?
   # The sort method rearragnes the elements in the list in an ascending order in place, modifying the original list

2. What does the `reverse()` method do?
   # The reverse method flips the order of the elemtns in place(last is first, first is last), no new list is created

3. What happens if you call `sort()` on a list that is already sorted?
   # if you call sort() on a already sorted list then nothing happens
"""

numbers = [4, 1, 7, 3, 5]
print("Original list:", numbers)

# Sort the list
numbers.sort()
print("After sorting:", numbers)

# Reverse the list
numbers.reverse()
print("After reversing:", numbers)
