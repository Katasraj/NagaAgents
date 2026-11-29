#Exercise 1: Word frequency

"""
text = "the cat and the hat and the bat"
words = text.split()

d={}

for w in words:
    if w in d:
        d[w] += 1
    else:
        d[w] = 1

print(d)
"""
##############################################################################################################################
# Exercise 2: Invert a dictionary, Swap keys and values. Assume values are unique.

"""
inv_dict={}

d={'a':1, 'b':2, 'c':3}
for k,v in d.items():
    inv_dict[v]=k

print(inv_dict)
"""

"""
d={'a':1, 'b':2, 'c':3}
inv_dict = {v:k for k,v in d.items()}
print(inv_dict)
"""

##############################################################################################################################
# Exercise 3: Group by value
"""
grades = {'Ann': 'A', 'Bob': 'B', 'Cid': 'A', 'Dee': 'B', 'Eve': 'C'}
# Expected: {'A': ['Ann', 'Cid'], 'B': ['Bob', 'Dee'], 'C': ['Eve']}

from collections import defaultdict

result =  defaultdict(list)

for name,grade in grades.items():
    result[grade].append(name)

result = dict(result)
print(result)
"""
##############################################################################################################################
# Exercise 4: Merge with summing
# Merge two dictionaries. If a key exists in both, add the values.
# Expected: {'x': 10, 'y': 12, 'z': 3}

"""
a = {'x': 10, 'y': 5}
b = {'y': 7, 'z': 3}

from collections import defaultdict

result = defaultdict(int)

for d in (a,b):
    for k,v in d.items():
        result[k] += v

print(dict(result))
"""

##############################################################################################################################
#Exercise 5: Dictionary comprehension
#Build a dictionary of squares for the even numbers from 1 to 10.
# Expected: {2: 4, 4: 16, 6: 36, 8: 64, 10: 100}

"""
d = {i:i**2 for i in range(2,11,2)}
print(d)
"""

##############################################################################################################################
# Exercise 6: Filter by value
# Keep only the items whose price is greater than 50.
# prices = {'pen': 10, 'bag': 80, 'book': 55, 'cap': 30}
# Expected: {'bag': 80, 'book': 55}

"""
from collections import defaultdict

result = defaultdict(int)
d = {'pen': 10, 'bag': 80, 'book': 55, 'cap': 30}
for k,v in d.items():
    if v > 50:
        result[k] = v

print(dict(result))
"""
##############################################################################################################################

# Exercise 7: Sort a dictionary
# Sort by value in descending order, then print the top 2 keys.
# scores = {'Ann': 82, 'Bob': 95, 'Cid': 70, 'Dee': 88}
# Expected: ['Bob', 'Dee']

"""
from collections import defaultdict

scores = {'Ann': 82, 'Bob': 95, 'Cid': 70, 'Dee': 88}
result = defaultdict(set)
"""
##############################################################################################################################

# Exercise 10: Two lists to a dictionary
# Combine the lists. Then do it again, but skip any pair whose value is None.
# keys = ['id', 'name', 'age', 'email']
# vals = [101, 'Naga', None, 'n@x.com']
# Expected: {'id': 101, 'name': 'Naga', 'email': 'n@x.com'}

keys = ['id', 'name', 'age', 'email']
vals = [101, 'Naga', None, 'n@x.com']

d = zip(keys, vals)
dictonary = {}
for k,v in d:
    dictonary[k] = v

print(dictonary)


