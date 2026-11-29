# filename: 06_Lists_Investigate_2.py
"""
Activity: Investigate the Code

1. Run the code below. It will cause an error!
2. Read the error message. What does it say?
3. Answer the questions in the comments below.

Questions:
1. Why did the line `print(instruments[4])` cause an `IndexError`?
   # it caused it because the index numbers available go from 0,1,2, and 3. However, the code calls on indexes 0,1,2,3, and 4. Therefore going over the limit.

2. What is the value of `list_length`? How is that number related to the *last valid index* of the list?
   # the value is 4. The last valid index is 1. The length counts how many items exist, the highest index is one less due to the count starting at 0.

3. How would you correctly print the last item of the list (`'Drums'`) using its index?
   # i would use index 3 so that way it would count from 0,1,2 and 3, exactly as many exist.
"""

instruments = ['Guitar', 'Piano', 'Bass', 'Drums']

list_length = len(instruments)
print("The number of instruments is:", list_length)

# This line will cause an error. Try to understand why!
print(instruments[4])
