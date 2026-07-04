# Try / Except


# print(3/0)


# try:
#     # کد هایی که ممکنه به ارور بخورن
# except ErrorType1:
#     # خطای نوع 1
# except (ErrorType2, ErrorType3):
#     # چند خطا با هم
# except Exception as e:
#     # همه ی خطا ها
# except:
#     # همه ی خطا ها رو میگیره که مشکله و بهتره نوعش نوشته بشه
# else:
#     # اگه ارور نداشته باشیم اجرا میشه و برای کل برنامه هستش
# finally:
#     # در هر شرایطی اجرا میشه



# try:
#     age = int(input("how old are you? "))
#     print(f"you are {age} years old")
# except ValueError:
#     print('you must enter a number')


# numbers = [10, 20, 30]
# try:
#     index = int(input("enter the index: "))
#     print(f"number: {numbers[index]}")
# except IndexError:
#     print("index out of range")
# except ValueError:
#     print("enter a number")



# def divide_numbers():
#     try:
#         first_number = float(input('enter the first number: '))
#         second_number = float(input('enter the second number: '))
#         result = first_number / second_number
#         print(f"divide result: {result}")
#     except (ValueError, ZeroDivisionError) as e:
#         if isinstance(e, ValueError):
#             print('please enter a valid number')
#         elif isinstance(e, ZeroDivisionError):
#             print('Error, Cannot divide by zero')
#     except KeyboardInterrupt:
#         print('\nOperation cancelled by user.')
# divide_numbers()



# def divide_numbers():
#     try:
#         first_number = float(input('enter the first number: '))
#         second_number = float(input('enter the second number: '))
#         result = first_number / second_number
#         print(f"divide result: {result}")
#     except ValueError:
#         print('please enter a valid number')
#     except Exception as e:
#         print(e)
# divide_numbers()



# num1 = 10
# try:
#     num2 = int(input('enter a number: '))
#     print(num1/num2)
# except ZeroDivisionError as e:
#     print(e)
# except ValueError as text_error:
#     print(text_error)
# except Exception as e:
#     print(e)
# else:
#     print("the program is correct")



# num1 = 10
# try:
#     num2 = int(input('enter a number: '))
#     print(num1/num2)
# except ZeroDivisionError as e:
#     print(e)
# except ValueError as text_error:
#     print(text_error)
# except Exception as e:
#     print(e)
# else:
#     print("the program is correct")
# finally:
#     print("hello")
    
    
