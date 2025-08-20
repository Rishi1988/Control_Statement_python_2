N = int(input("Enter Number: "))
sum_of_digits = sum(int(digit) for digit in str(abs(N)))
print("Sum of digits:", sum_of_digits)
