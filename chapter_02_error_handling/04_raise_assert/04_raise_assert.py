# raise / assert




# raise

# def login(username, password):
#     if len(password) < 8:
#         raise ValueError("password must be at least 8 characters")
#     if username == "" or password == "":
#         raise ValueError("username or password cannot be empty")
#     print('you are logged in successfully')
# login('arvin', '1234')


# def divide(a, b):
#     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
#         raise TypeError("Both inputs must be numeric!")
#     if b == 0:
#         raise ValueError("You can't divide by zero!")
#     return a / b
# print(divide("10", 2))
# print(divide(10, 0))
# print(divide(10, 2))



# assert

# def apply_discount(price, discount):
#     assert 0 <= discount <= 100, "Discount must be between 0 and 100!"
#     return price - (price * discount / 100)
# print(apply_discount(1000, 150))
# print(apply_discount(1000, 50))


# users = {}
# def register_user(username, email):
#     assert username, "Username cannot be empty"
#     assert email, "Email cannot be empty"
    
#     if username in users:
#         raise ValueError(f"Username '{username}' is already taken")
#     if "@" not in email or "." not in email.split("@")[-1]:
#         raise ValueError(f"Email '{email}' is not valid")
    
#     users[username] = email
#     print(f"User '{username}' registerd successfully with email '{email}'")

# def get_user_email(username):
#     if username not in users:
#         raise KeyError(f"User '{username}' not found in registry")
#     return users[username]

# register_user('arvin', 'arvinmaroufi.dev@gmail.com')

