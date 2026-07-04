# Context Manager


# f = open("data.txt", "w")
# try:
#     f.write("Hello world")
#     1 / 0
# except:
#     print("Error!")
# finally:
#     f.close()



# with open("data.txt", "w") as f:
#     f.write("Hello Arvin")
#     raise ValueError("oops")
# print("file closed")



# with open("test.txt", "w") as f:
#     f.write("First line\nSecond line\n")
    
# with open("test.txt", "a") as f:
#     f.write("This line has been added\n")

# with open("test.txt", "r") as f:
#     content = f.read()
#     print("Content:")
#     print(content)

# with open("test.txt", "r") as f:
#     for line in f:
#         print("→", line.strip())

# with open("test.txt", "r") as f:
#     lines = f.readlines()
#     print(lines)

        
        
# with open("test.txt", "r") as infile, \
#     open("output.txt", "w") as outfile:
#         for line in infile:
#             outfile.write(line.upper())


# __enter__()
# __exit__()