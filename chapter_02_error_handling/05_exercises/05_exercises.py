# 1. User registration

# def register(name, email, password):
#     if not name.split():
#         raise ValueError("Name cannot be empty")
#     if "@" not in email:
#         raise ValueError("Email must contain @")
#     if len(password) < 8:
#         raise ValueError("Password must be at least 8 characters long")

#     print("Registration successful")
    
# try:
#     register("arvin", "arvin@gmail.com", "arvin123456789")
# except ValueError as e:
#     print(f"Error: {e}")



# 2. Calculator

def calculator():
    while True:
        try:
            print("\n1. Addition | 2. Subtraction | 3. Multiplication | 4. Divide | 5. Exit")
            choice = input("Choice: ")

            if choice == "5":
                print("Goodbye!")
                break
            
            assert choice in "1234", "Invalid choice!"

            a = float(input("First number: "))
            b = float(input("Second number: "))
            
            if choice == "1": result = a + b
            elif choice == "2": result = a - b
            elif choice == "3": result = a * b
            elif choice == "4":
                if b == 0:
                    raise ZeroDivisionError("Division by zero!")
                result = a / b
        except ValueError:
            print("You must enter a number!")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except AssertionError as e:
            print(f"Error: {e}")
        else:
            print(f"Result: {result}")
        finally:
            print(70*"-")

calculator()            
            









