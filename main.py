from calculator import calculate,evaluate
while True:
     try:
         expression = input("")
     except KeyboardInterrupt:
         break
     print(calculate(expression))