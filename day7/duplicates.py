#Program that remove duplicates from a list while preserving the original order
list1=[10,20,30,40,50,20,30,10]
unique_numbers=[]
for element1 in list1:
        if element1 not in unique_numbers:
            unique_numbers.append(element1)
print(unique_numbers)
