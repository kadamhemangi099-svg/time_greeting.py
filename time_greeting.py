t = int(input("Enter hour (0 - 23): "))

if t >= 0 and t < 12:
	print("Good Morning")

elif t >= 12 and t < 16:
	print("Good Afternoon")
	
elif t >= 16 and t < 20:
	print("Good Night")
	
else:
	print("Invalid time")