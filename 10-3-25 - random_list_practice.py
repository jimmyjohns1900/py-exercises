"""Exercise 1 """
"""How I did it"""
raw_users = ['  Alice  ', 'BOB', '', '  ', 'Eva', ' carl ']
# ➤ Expected: ['alice', 'bob', 'eva', 'carl']

temp_list = []
trash = []
final_list = []

for each_name in raw_users:
    lowercase = each_name.lower() #turn each name lowercase
    stripped_name = lowercase.strip() #strip white space from each name
    temp_list.append(stripped_name) #append these to a temp list
    if len(stripped_name) < 1: #if the size of a given name is under 3 it is probably garbage
        no_name = stripped_name #assign a new value to all such names
        trash.append(no_name) #append them to the trash list

for every_name in temp_list:
    if every_name not in trash:
        final_list.append(every_name)
    
print(final_list)

"""GPT Improvements"""

raw_users = ['  Alice  ', 'BOB', '', '  ', 'Eva', ' carl ']

final_list = []
for each_name in raw_users:
    cleaned = each_name.lower().strip() #applies both methods to the same thing
    if len(cleaned) > 0:     # keep only non-empty strings
        final_list.append(cleaned)

print(final_list)  # ['alice', 'bob', 'eva', 'carl']
