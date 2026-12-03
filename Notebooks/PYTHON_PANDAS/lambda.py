# import pandas as pd

# numbers=[2,5,6,7,8]

# def even_varab(val):
#     if val%2==0:
#         return True

# a=list(filter(even_varab,numbers))
# print(a)

# Here are 5 beginner-level Python practice questions on the `filter()` function. Try to solve them using a function and `list(filter(...))`, just like your example. No answers included so you can practice.

# ### Question 1: Filter Odd Numbers

# Given the list below, use `filter()` to select only the odd numbers.

# ```
# numbers = [2, 5, 6, 7, 8, 9, 11, 14]
# # 
# # 
# # ```
# def odd_number(var):
#     if var%2!=0:
#         return True 
# print(list(filter(odd_number,numbers)))
#
# Expected output:

# ```
# [5, 7, 9, 11]
# ```

# ### Question 2: Filter Numbers Greater Than 10

# Use `filter()` to select numbers greater than 10.

# ```
# numbers = [4, 12, 7, 18, 25, 9, 30]
# # ```
# def greater_Number(val):
#     if val>10:
#         True
# a=list(filter(greater_Number,numbers))
# print(a)
# # Expected output:

# ```
# [12, 18, 25, 30]
# ```

# ### Question 3: Filter Positive Numbers

# Use `filter()` to select only positive numbers.

# ```
# numbers = [-5, 10, -2, 0, 8, -9, 15]
# ```

# Expected output:

# ```
# [10, 8, 15]
# ```

# ### Question 4: Filter Names Starting With 'A'

# Use `filter()` to select names that start with the letter `A`.

# # ```
# names = ['Amit', 'Ram', 'Anita', 'Sita', 'Arun', 'Hari']
# # ```

# def start_name(var):
#     if var.startswith('A'):
#        return True
# a=list(filter(start_name,names))
# print(a)

# Expected output:

# ```
# ['Amit', 'Anita', 'Arun']
# ```

# ### Question 5: Filter Students Who Passed

# Use `filter()` to select students who scored 50 or more marks.

# ```
marks = [35, 60, 45, 80, 50, 25, 95]
# ```
double =lambda x: x>50 
a=list(filter(double,marks))
print(a)
# Expected output:

# ```
# [60, 80, 50, 95]
# ```

# Hint: For each question, follow this structure:

# ```
# def condition(value):    if ...:        return Trueresult = list(filter(condition, data))print(result)
# ```

# Try solving all five questions in your Jupyter Notebook.