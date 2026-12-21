#Write a Python program that identifies the character appearing most frequently in a string.
text="pProgramming"
text=text.lower()
frequency={}
count=1
for char in text:
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char]=1
print(frequency)
