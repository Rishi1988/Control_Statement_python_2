A = int(input("Enter Number: "))
A = str(A)
reversed_A = A[::-1]

if A == reversed_A:
    print("Palindrome")
else:
    print("Not Palindrome")
