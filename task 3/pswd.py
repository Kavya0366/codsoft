import random
import string

# Function to generate password
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

# User input
length = int(input("Enter the password length: "))

# Generate password
password = generate_password(length)

# Display password
print("Generated Password:", password)

# Save output to a separate txt file
with open("generated_password.txt", "w") as file:
    file.write("Generated Password: " + password)

print("Password saved successfully in generated_password.txt")