def digit_root(num):
   """
   Вычисляет цифровой корень натурального числа.
   
   Алгоритм:
   1. Разбить число на цифры по разрядам
   2. Сложить эти цифры
   3. С суммой сделать то же самое: разбить на цифры и сложить
   4. Повторять, пока не получится одна цифра (от 1 до 9)
   """
   
   while num >= 10:
       
       digits = []
       temp = num
       while temp > 0:
           digit = temp % 10        
           digits.append(digit)     
           temp //= 10              
       
       num = sum(digits)
       
   return num

print(digit_root(889987 ))
print(digit_root(16))
print(digit_root(8811))
print(digit_root(10000000))
