#Program that remove duplicates from a list while preserving the original order
list1=[10,20,30,40]
list2=[5,10,15,50]
unique_numbers=[]
for element1 in list1:
    # for element2 in list2:
        if element1 not in list2:
            unique_numbers.append(element1)
print(unique_numbers)
