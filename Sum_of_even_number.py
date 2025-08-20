def sum_even_numbers(A):
  total_sum = 0
  for i in range(2, A + 1, 2):  
    total_sum += i
  return total_sum
A =int(input('enter number')) 
result = sum_even_numbers(A)
print(result)