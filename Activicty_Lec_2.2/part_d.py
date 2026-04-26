total = 0

while True:
    num = int(input("Enter a number: "))#Please enter -999 to stop.
    
    if num == -999:
        break
    
    total += num

print("Sum of the number List is:", total)
