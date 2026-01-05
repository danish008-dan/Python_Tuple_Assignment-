# 1. Reverse the tuple
''''
Given - tuple1 = (10, 20, 30, 40, 50)
Expected output: (50, 40, 30, 20, 10)
'''

# Solution
tuple1 = (10, 20, 30, 40, 50)
tuple1 = tuple1[::-1]
print(tuple1)

# 2. Acess value 20 from the tuple
''''
Given - tuple1 = (\"Orange\", [10, 20, 30], (5, 15, 25))
Expected output: 20
'''

# Solution
tuple1 = ("Orange", [10, 20, 30], (5, 15, 25))
# understand indexing
# tuple1[0] = 'Orange'
# tuple1[1] = [10, 20, 30]
# list1[1][1] = 20

print(tuple1[1][1])

# 3. Create a tuple with single item 50

# Solution
tuple1 = (50, )
print(tuple1)

# 4. Unpack the tuple into 4 variables
''''
Given - tuple1 = (10, 20, 30, 40)
Expected output: tuple1 = (10 ,20, 30, 40)
YOUR CODE - 
 
\r\nprint(a) # should print 10 
\r\nprint(b) # should print 20 
\r\nprint(c) # should print 30 
\r\nprint(d) # should print 40 
'''

# Solution
tuple1 = (10, 20, 30, 40)

# unpack tuple into 4 variables
a, b, c, d = tuple1
print(a)
print(b)
print(c)
print(d)

# 5. Swap two tuples in python
''''
Given - tuple1 = (11, 22)\r\ntuple2 = (99, 88)
Expected output: (99, 98)\r\ntuple2: (11, 22)
'''

# Solution
tuple1 = (11, 22)
tuple2 = (99, 98)
tuple1, tuple2 = tuple2, tuple1
print(tuple2)
print(tuple1)

# 6. Copy specific elements  from one tuple to a new tuple
''''
tuple1 = (11, 22, 33, 44, 55, 66)
Expected output: tuple2: (44, 55)
'''

# Solution
tuple1 = (11, 22, 33, 44, 55, 66)
tuple2 = tuple1[3 : -1]
print(tuple2)

# 7. Modify the tuple
''''
Given - tuple1 = (11, [22, 33], 44, 55)
Expected output: tuple1 = (11, [222, 33], 44, 55)
'''

# Solution
tuple1 = (11, [22, 33], 44, 55)
tuple1[1][0] = 222
print(tuple1)

# 8. Sort a tuple of tuples by 2nd item
''''
Given - tuple1 = ((\'a\', 23), (\'b\', 37), (\'c\', 11), (\'d\', 29))
Expected output: ((\'c\', 11), (\'a\', 23), (\'d\', 29), (\'b\', 37)
'''

# Solution
tuple1 = (('a', 23), ('b', 37), ('c', 11), ('d', 29))
tuple1 = tuple(sorted(list(tuple1), key = lambda x: x[1]))
print(tuple1)

# 9. Counts the number of occurrences of item 50 from a tuple
''''
Given - tuple1 = (50, 10, 60, 70, 50)
Expected output: 20
'''

# Solution
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

# 10. Check if all items in the tuple are the same
'''
Given - tuple1 = (45, 45, 45, 45)
Expected output: True
'''

# Solution
def check(d):
    return all( i == d[0] for i in d)

tuple1 = (45, 45, 45, 45)
print(check(tuple1))

# =====================  COMPLETED ======================= #
