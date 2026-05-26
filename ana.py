a = input("Enter first string: ")
b = input("Enter second string: ")

if sorted(a) == sorted(b):
    print("It is an Anagram")
else:
    print("It is not an Anagram")