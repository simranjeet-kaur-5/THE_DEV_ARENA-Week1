# Average Temperature Calculator

print("Average Temperature Calculator")
n = int(input("Enter the number of temperature readings: "))

temperatures = []
for i in range(n):
    temp = float(input(f"Enter temperature {i+1}: "))
    temperatures.append(temp)

average = sum(temperatures) / n
print(f"The average temperature is: {average:.2f}")

