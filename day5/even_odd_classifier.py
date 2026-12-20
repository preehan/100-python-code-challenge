#Program that classifies even and odd entries in the list
numbers=[12,7,9,24,31,16,5,10]
even_numbers=[]
odd_numbers=[]
for num in numbers:
    if num%2==0:
        even_numbers.append(num)
    else:
         odd_numbers.append(num)
print(f"{even_numbers} \n {odd_numbers} ")