#Program that returns the largest difference in two lists
list1=[10,20,30,40]
list2=[5,10,15,50]
difference=[]
for element in range(len(list1)):
        diff=abs(list1[element]-list2[element])
        difference.append(diff)
print(difference)
largest=difference[0]
for diff in difference:
        if diff>largest:
                largest=diff
print(f"The maximum difference is={largest}")