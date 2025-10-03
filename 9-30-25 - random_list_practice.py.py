"""GIVEN A LIST OF WORDS, REVERSE EACH WORD BUT KEEP THE ORDER OF THE LIST THE SAME"""

words = ["hello", "world", "python", "rocks"]

# Your code here
# Output: ['olleh', 'dlrow', 'nohtyp', 'skcor']

hello = ["hello"]
#if you do length on a list/tuple, it shoots out a count of the items in the list
#but if you do one on a string, it counts the elements in that string
multiple_choice = ["help", "hide", "fight"]
sample_word = "help"
sample_tuple = {"harm", "run", "fight", "smelter", "i", 2, 26.28}

# def lengther(a, b):
#     length_mug = len(b)
#     print(length_mug)
#
# lengther(hello, sample_word)
#

# def word_reverser(a, b):
#     length_mug = b[::-1]
#     print(length_mug)
#
# word_reverser(hello, sample_word)

"""WHERE YOU FUCKED UP"""
# def word_in_list_reverser(a):
#     for x in a:
#         list_reversed = x[::-1]
#         new_list = list_reversed.append()
#     print(list_reversed)
#
# word_in_list_reverser(words)

"""FIXED"""
# def word_in_list_reverser(a):
#     weird_list = []
#     for x in a:
#         list_reversed = x[::-1]
#         weird_list.append(list_reversed)
#     print(weird_list)
#
# word_in_list_reverser(words)

"""ALT"""

# def word_in_list_reverser_short(a):
#     print([word[::-1] for word in a])
#
# word_in_list_reverser_short(words)

"""#2 - Given a list of tuples, convert them into a single flat list."""
tuples = [(1, 2), (3, 4), (5, 6)]

# Your code here
# Output: [1, 2, 3, 4, 5, 6]

# def de_tupler(a):
#     new_jawn = [] #make a new list
#     for lil_bunch in a: #for every tuple group
#         for every_jont in lil_bunch: #for every item in the tuple group
#             new_jawn.append(every_jont) #add every item to the new list
#     print(new_jawn)

# de_tupler(tuples)

"""advanced!"""

# def de_tupler_shortie(a):
#     new_jawn = [each_num for tuple_group in a for each_num in tuple_group]
#     print(new_jawn)
# de_tupler_shortie(tuples)

"""Exercise 3"""
"""Given a list with duplicates, return a new list with duplicates removed, but preserve the original order."""
nums = [100, 100, 2, 3, 2, 4, 3, 5]
# Your code here
# Output: [1, 2, 3, 4, 5]

"""WORKS"""
# def de_duper(a):
#     new_list = []
#     for each_num in a:
#         if each_num not in new_list:
#             new_list.append(each_num)
#     print(new_list)
#
# de_duper(nums)

"""Streamlined, but can vary due to set method """
def de_dupe_sets(a):
    streamlined = set(a)
    print(streamlined)

de_dupe_sets(nums)

"""Exercise 4"""
"""Sort a list of (name, score) tuples by the score (second element) in ascending order."""
students = [("Alice", 88), ("Bob", 67), ("Charlie", 95)]

# Your code here
# Output: [('Bob', 67), ('Alice', 88), ('Charlie', 95)]


