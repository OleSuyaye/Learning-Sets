# Sets
a = {1,2,3,6,9,5}
b = {8,10,4,1,2,3}

# Combine all values in both sets (No duplictes in the end product)
c = a.union(b)
print(c)
# Check shared values between the sets.
d = a.intersection(b)
print(d)
# Check what is in set a and not in set b and vice versa
e = a.difference(b)
print(e)
f = b.difference(a)
print(f)
# Combine all non-shared values in both sets
g = b.symmetric_difference(a)
print(g)

# Set relationship
# Returns True if ALL items in set a appear in set b and False if not
print(a.issubset(b))
# Returns True if items in set b contain ALL items of set a
print(b.issuperset(a))
#Returns True if both share no items
print(a.isdisjoint(b))