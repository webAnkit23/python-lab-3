
#Binary to decimal
binary = int(input("Enter a binary number: "))
decimal = 0
base = 1
while binary > 0:
    rem = binary%10
    decimal += rem*base
    base = base*2
    binary = binary//10
print("Decimal: ",decimal)