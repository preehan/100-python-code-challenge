#Program to find the second largest number via built-in functions
numbers = [12, 45, 23, 67, 45, 89, 34, 89, 56]
unique_numbers=set(numbers)
sorted_list=sorted(unique_numbers,reverse=True)
sec_maximum=sorted_list[1]
print(f"Second largest number: {sec_maximum}")