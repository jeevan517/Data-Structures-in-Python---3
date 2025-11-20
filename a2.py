myset = {1,1,1,2,2,3,4,4,4,4,5,5,5,5,5,5}
print(myset)

myset.add(6)
print(myset)

set1 = myset
set2 ={3,4,5,6,7,8}

diff = set2.difference(set1)
print(diff)

symmetric = set1.symmetric_difference(set2)
print(symmetric)