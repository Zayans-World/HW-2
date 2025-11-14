x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))
z = int(input("Enter the value of z: "))

list = [x,y,z]
list.sort()
x,y,z = list

print("The value of x is: ",x)
print("The value of y is: ",y)
print("The value of z is: ",z)