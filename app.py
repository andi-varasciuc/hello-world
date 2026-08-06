age = 67
if age >= 18 and age <= 65:
    print("Eligible")
else:
    print("Not Eligible")

print("Second Commit")


count = 0
for number in range(1, 10):
    if number % 2 == 0:
        count += 1
        print(number)
print("Total even numbers:", count)
