# sum of even numbers in a range
first_num = int(input("enter first number: "))
second_num = int(input("enter second number: "))

even_total = 0

if first_num > second_num:
    first_num, second_num = second_num, first_num

for value in range(first_num, second_num + 1):
    if value % 2 == 0:
        even_total += value

print("even sum:", even_total)


# multiplication table with step
multiplier = int(input("enter table number: "))
start_val = int(input("enter lower limit: "))
end_val = int(input("enter higher limit: "))
step_val = int(input("enter step: "))

for current in range(start_val, end_val + 1, step_val):
    print(f"{multiplier} x {current} = {multiplier * current}")


# multiples of 4 in rows of 4
printed_count = 0

for num in range(4, 49, 4):
    print(num, end=" ")
    printed_count += 1
    if printed_count % 4 == 0:
        print()


# minimum of three numbers or equal
a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))

if a == b == c:
    print("all numbers are equal")
elif a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)


# sum of squares from 1 to n
limit = int(input("enter a positive number: "))

squares_sum = 0

for k in range(1, limit + 1):
    squares_sum += k ** 2

print("sum of squares:", squares_sum)


# print negative numbers from list
items = input("enter numbers separated by space: ").split()

for item in items:
    if int(item) < 0:
        print(item)


# check alphanumeric input
user_input = input("enter text: ")

if user_input.isalnum():
    print("valid alphanumeric text")
else:
    print("contains spaces or special characters")


# count uppercase letters
sentence = input("enter text: ")

upper_total = 0

for ch in sentence:
    if ch.isupper():
        upper_total += 1

print("uppercase letters count:", upper_total)