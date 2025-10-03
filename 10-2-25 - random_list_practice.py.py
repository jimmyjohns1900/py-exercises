# nums = [10, 3, 4, 9, 7, 2, 1, 11]
# # ➤ Expected: [7, 1, 11]
# # (you must use slicing — filter first, then slice)


data = [99, 101, 103, 105, 107, 109, 111]
# ➤ Get: [107, 105, 103] ← middle 3 in reverse

print(data[-3:-6:-1])

# samples = list(range(1, 21))  # [1, 2, ..., 20]
# # ➤ Expected: [1, 2, 3, 18, 19, 20]
# first = samples[:3]
# # print(first)
#
# second = samples[17:20]
# # print(second)
#
# final = first + second
# print(final)

# a = ['a', 'b', 'c', 'd']
# # ➤ Expected: ['b', 'c']
#
# print(a[1:3])

""""""
# a = ['a', 'b', 'c', 'd', 'e']
# # ➤ Expected: ['d', 'e']
#
# new_list = a[3:]
# print(new_list)


# a = ['a', 'b', 'c', 'd', 'e']
# # ➤ Expected: ['a', 'b', 'c']
#
# new_list = a[:3]
# print(new_list)

""""""
# a = [1, 2, 3]
# # b = ???  # ← copy `a` here
# # a.append(4)
# # b should still be: [1, 2, 3]
#
# c = a
# b = c
# print(b)

"""too easy"""

# nums = [1, 2, 2, 3, 1]
# # ➤ Expected: [1, 2, 3]
#
# # de_dupe = []
# # for each_num in nums:
# #     if each_num not in de_dupe:
# #         de_dupe.append(each_num)
# #
# # print(de_dupe)



# """Too easy"""
#
# things = ['x', 'y', 'z']
# # ➤ Expected: 3
#
# length = len(things)
# print(length)


"""Getting better"""

# nums = [5, 3, 9, 1]
# #find smallest number - 1
#
# start_num = nums[0]
#
# for each_num in nums:
#     if each_num < start_num:
#         start_num = each_num
#
# print(start_num)

"""1st version"""
# nums = [5, 3, 9, 1]
# # ➤ Expected: 9
#
# biggest = max(nums)
#
# print(biggest)

"""2nd v"""

# nums = [5, 3, 9, 1]
# # ➤ Expected: 9
#
# start_num = nums[0]
#
# for each_num in nums:
#     if each_num > start_num:
#         start_num = each_num
#
# print(start_num)
"""1"""

# words = ['a', 'b', 'c']
# # ➤ Expected: ['c', 'b', 'a']
#
# words.reverse()
# print(words)
#
"""2"""
# words = ['a', 'b', 'c']
# # ➤ Expected: ['c', 'b', 'a']
#
# reversed_quick = words[::-1]
# print(reversed_quick)
"""2 """
# nums = [1, 2, 3, 4, 5, 6]
# # ➤ Expected: [2, 4, 6]
#
# even_nums = []
# for each_num in nums:
#     if each_num % 2 == 0: #if every number we're testing is divisible by 2
#         even_nums.append(each_num)
#
# print(even_nums)
#
#
#

"""3"""
# nums = [1, 2, 3]
# # ➤ Expected: [2, 4, 6]
# new_nums = []
# for each_num in nums:
#     temp_num = each_num * 2 #imaginary, temp placeholder
#     new_nums.append(temp_num) - #append tot he thing that lives outside the hting
# print(new_nums)
