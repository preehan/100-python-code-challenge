#Program that finds the missing number
num_list=list(map(int, input("Enter a sequence of numbers separated by spaces: ").split()))
for num in range(1,len(num_list)+2):
    if num not in num_list:
        missing=num
        print(f"Missing={missing}")
        break
else:
        print("No number is missing")
print(missing)

