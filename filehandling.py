#read
# f = open("file.txt", "r")
# print(f.read())
# f.close()

# write
# f = open("file.txt", "w")
# f.write("mohhitttt")
# f.close()

#appened
# f = open("file.txt", "a")
# f.write("\nHey Mohit!")
# f.close()

#read in binary mode
# f = open("file.txt", "rb")
# content = f.read()
# print(content)
# f.close()

#write in binary mode
# f = open("file.txt", "wb")
# f.write(b"Heyy Mohit!")
# f.close()

#update mode
f = open("file.txt", "r+")
print(f.read())
f.write("Hello Mohit")
f.close()