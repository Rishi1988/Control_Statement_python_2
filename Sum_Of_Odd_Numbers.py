A = int(input("Enter A: "))
sum_of_odds = 0
for i in range(1, A + 1, 2):  
    sum_of_odds += i
print("Sum of odd numbers from 1 to", A, "is:", sum_of_odds)
