# align labels to the left using longest item width
def align_labels(labels):
    if len(labels) == 0:
        return 0
    max_len = max(len(label) for label in labels)

    for label in labels:
        print(label.ljust(max_len))

    return max_len


labels = ["ID", "Username", "Email", "Password"]
align_labels(labels)


# validate and return an even positive integer
def get_even_positive_int():
    raw_val = input("Enter an even positive integer: ")
    if raw_val.isdigit():
        value = int(raw_val)
        if value > 0 and value % 2 == 0:
            return value
        else:
            return 0
    else:
        return 0


output = get_even_positive_int()

if output == 0:
    print("Invalid input. Please enter a positive even integer.")
else:
    print(output)


# outer function returning inner function for multiplication
def make_multiplier():
    def multiply(x, y):
        return x * y

    return multiply


calc = make_multiplier()
print(calc(4, 6))