set1 = {11, 11, 11, 11, 11, 11, 11, 11}
print(set1)
set1.add(12)
set1.add(13)
set1.add(25)
set1.add(14)
set1.remove(13)
set1.discard(14)
for i in set1:
    print(i)
set1.pop()
#print(set1[1])
set2 = {1,2 ,3 ,4 ,5 ,6 ,6 ,7 , 100,8 ,99,0 }
set3 = set1|set2
print(set3)
set4 = set2.intersection(set3)
print(set4)
set5 = set2.symmetric_difference(set1)
print(set5)