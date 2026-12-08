# #locl scope 
# def student():
#     name="Mohit"
#     print(name)
# student()

# #locl scope 
# def student():
#     name="Mohit"
#     print(name)
# student()

# #Global Scope
# x=100

# def my_function():
#     print(x)

# my_function()
# print(x)


# count = 0
# def add():
#     global count 
#     count= count+1
# add()
# add()
# print(count)

# x=10
# def test():
#     x=99
#     print("x",x)
# x
# test()


# def outer():
#    print("this is outer function")

#    def inner():
#     print(" this is inner function")

#    inner()
# outer()

# namespace
# local #enclosing #global #builtin
# x ="global"
# def outer():
#     x= "enclosing"
#     def inner():
#         x = "local"
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x)
# print(len("pyhton"))

#unboundlocalerror
# n=1 
# def f():
#     n=+1
# f()

# #nameerror
# def f():
#     global y
#     y=5
# f()
# print(y)

# #syntaxerror (global)
# def f():
#     global a
#     print(a)
# a = 10 
# f()

