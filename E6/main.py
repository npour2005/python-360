# scores = [12,15,18]
# scores_doubles = []


# for i in scores :
#     scores_doubles.append(i*2)
    
# print(scores_doubles) 

# scores = [12,15,18]
# scores_doubles = [i*2 for i in scores]
# print(scores_doubles)


# names = ["ali","reza","hasan"]
# uppered_names = [name.upper() for name in names if name == "hasan"]
# print (uppered_names)

# def add (a,b):
#     return a+b
# res = add(2,3)
# print(res)


# add = lambda a,b : a+b
# res = add(2,3)
# print(res)


# number = int(input("enter your number :"))
# print(10/number)

# try :
    
#     number = int(input("enter your number :"))
#     print(10/number)
# except ZeroDivisionError:
#     print("zerodivision ")
# except ValueError:
#     print("value error")
# except:
#     print("naaaaaa")


# def divide(a,b):
#     if b ==0 :
#         raise ZeroDivisionError("مخرج نباید صفر باشد")
#     return a/b

# res= divide(10,0)
# print(res)


# import calculator as d

# print(d.add(1,2))
# print(d.minus(1,2))


from calculator import add, minus

print(add(1, 2))
print(minus(1, 2))