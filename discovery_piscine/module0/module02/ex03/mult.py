print("Enter the first number")
first = int(input())

print("Enter the second number")
second = int(input())

result = first * second

print(f"{first} x {second} = {result}")

if result > 0:
	print("the result is positive.")
elif result < 0:
	print ("the result is negative")
else:
	print ("the result is positive and negative")
