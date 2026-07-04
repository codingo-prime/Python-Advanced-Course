# File Handling


# open("filename.txt", "mode")


# r , w , a , x , r+ , w+ , a+



# f = open("text.txt", "r")
# content = f.read()
# print(content)
# f.close()


# f = open("text.txt", "r")
# line1 = f.readline()
# print(line1)
# line2 = f.readline(7)
# print(line2)


# f = open("text.txt", "r")
# all_lines = f.readlines()
# print(all_lines)
# f.close()


# f = open("text.txt", "r")
# for i in f:
#     print(i)
# f.close()


# f = open("text2.txt", "w")
# f.write("hello\n")
# f.write("arvin")
# f.close()

# f = open("text2.txt", "w")
# f.writelines(["title1\n", "title2\n", "title3"])
# f.close()


# file1 = open("file1.html", "w")
# file2 = open("file2.css", "w")
# file3 = open("file3.js", "w")



# file_name = input("Enter the file name: ")
# file = open(f"{file_name}.txt", "w")



# f = open("text.txt", "a")
# f.write("\nIm a programmer")
# f.write("\nIm from saqqez")
# f.close()



# try:
#     f = open("new_file.txt", "x")
#     f.write("Hello Friends")
#     f.close()
#     print("File created")
# except FileExistsError:
#     print("This file already exists!")




# f = open("text.txt", "r+")
# print("Current content:")
# print(f.read())
# print(70*"-")

# f.write("\nThis line was added with r+")
# f.seek(0)
# print("After writing:")
# print(f.read())
# f.close()




# f = open("temp.txt", "w+")
# f.write("This file was created with w+")
# f.seek(0)
# print(f.read())
# f.close()



# f = open("text.txt", "a+")
# f.write("\nadded with a+")
# f.seek(0)
# print("Full content:")
# print(f.read())
# f.close()





# def log_action(action):
#     f = open("log.txt", "a")
#     f.write(action + "\n")
#     f.close()

# def show_log():
#     try:
#         f = open("log.txt", "r")
#         print("Program log:")
#         for line in f:
#             print("→", line.strip())
#         f.close()
#     except FileNotFoundError:
#         print("No log yet!")

# log_action("Program started")
# log_action("User logged in")
# log_action("File saved")
# show_log()



# try:
#     f = open("counter.txt", "r")
#     count = int(f.read())
#     f.close()
# except FileNotFoundError:
#     count = 0
# count += 1
# f = open("counter.txt", "w")
# f.write(str(count))
# f.close()
# print(f"You are visitor number {count}!")