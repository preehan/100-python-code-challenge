#Program that finds the first non-repeating character in a string
text=input("Enter a string:").lower()
frequency={}
for char in text:
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char]=1
for char in frequency:
    if frequency[char]==1:
        print(f"First Non-repeating character={char}")
        break
else:
     print("No non-repeating character found")