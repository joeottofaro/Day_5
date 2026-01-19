import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
random_password = []
# Will be used to store the random_password list as a string
password = ""

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Will run the for loop based on the users entry
for i in range(0, nr_letters):
    random_password.append(random.choice(letters))

for i in range(0, nr_symbols):
    random_password.append(random.choice(symbols))

for i in range(0, nr_numbers):
    random_password.append(random.choice(numbers))

random.shuffle(random_password)

# Will store each char in random_password in password which is a string not a list
for i in random_password:
    password += i

print(f"Your password is: {password}")
