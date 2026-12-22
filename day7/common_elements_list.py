#Program that finds out the common elements in the two lists
list1=[1,2,3,4,5,6]
list2=[4,5,6,7,8,9]
common=[]
for element1 in list1:
    for element2 in list2:
        if element1==element2:
            common.append(element1)
print(f"Common Elements={common}")
