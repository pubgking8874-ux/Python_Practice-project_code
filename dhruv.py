
# nam = "dhruv yadav "
# print(nam[3])


# num = "i am don. And John banaga Don Don Don Don "
# num= num.capitalize()
# print(num)

# doc="learning python is very important or this time . When you're want to be a professional "
# doc = doc.replace("very","most ")
# print(doc)

# age = int(input("enter you're age: "))

# if(age >= 20 ):
#     print("You're elagibale for voting ")
# elif(age <= 20 ):
#     print("Your're not elagibale for voating ")

# num = int(input("enter your number: "))
# if(num %2==0):
#     print("Even :", num)
# else:
#     print("ODD", num)


# num = int(input("enter your number: "))
# Num = num % 2 ==0
# if(Num == True):
#     print("Even")
# else:
#     print("ODD")
# a = int(input("enter your number:"))
# b = int(input("enter your number:"))
# c= int(input("enter your number:"))
# if(a > b and a > c):
#     print("A number is : ", a)
# elif(b > c):
#     print("B number is :", b)
# else:
#     print("C number is :", c)

# num = int(input("Enter your'e number: "))
# if(
#     num % 7 == 0
# ):
#     print("Multiple of 7:", num )
# else:
#     print("Not multiple of 7:" ,)


# list = [569 , 895 , 25 , 2654 , 65 , 25 , 154 , 55 ]
# list.append(201)
# list1 = list
# list1.insert(3,15)
# print(list1)
# movie1= input("Enter your movie name: ")
# movie2= input("Enter your movie name: ")
# movie3= input("Enter your movie name: ")
# fav = [movie1 , movie2 , movie3]
# print("Your favrate movies name:" ,fav)

# grade = [ "B" , "E", "F" , "G", "A", "C" , "Z" , "A" , "T"]
# grade.sort()
# print(grade)
# num = ()
# num1 = []
# num2 = {}
# num3= set()
# name= ""
# int = 32
# my_Float= 0.0
# print(type(num))
# print(type(num1))
# print(type(num2))
# print(type(num3))
# print(type(int))
# print(type(name))
# print(type(my_Float))


# subject= {"python","C++", "Java","Javascript","python","kotlin","Java","C++"}
# print(type(subject))
# print("needed to classes:", len(subject))
# dict= {}
# phy=int(input("phy marks:"))
# dict.update({"phy":phy})
# chem=int(input("Chem marks:"))
# dict.update({"chem":chem})
# math=int(input("math marks:"))
# dict.update({"math": math})
# print("Your numbers:" , dict)

#Print 0 to 100 number >>>>>
# num = 0
# while num <=100 :
#     print(num)
#     num = num + 1
# n= int(input("enter your number:"))
# i= 1
# while i<=10:
#     print(n*i)
#     i+=1
# i = 1
# while i<=10:
#     print(i*i)
#     i+=1
# nums = [1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx < len(nums):
#     print(nums[idx])
#     idx +=1


# i =1
# while i<=15:
#     if(
#         i==8
#     ):
#         break
#     print(i)
#     i+=1
 
# i = 1 
# while i<=15:
#     if( i % 2 != 0 ):
#     i += 1
#     print(i)
        


# str= "dhruvyadavjji"


# for char in str:
#     if(char == "y"):
#      print(char)
#     break
# else:print("code end")

# for el in range(11):
#     print(el)

# print("end")

# for el in range (1, 20):
#     print(el)
# print("end")

# for el in range(1, 23, 3):
#     print(el)
    
# b = 8
# sum=0
# for i in range(1 , b+1):
#     sum +=1
#     print("total sum: ", i)
# x = int(input("enter your number: "))
# sum = x+1
# for i in range(15, sum+1):
#     print(i
while True : 

    try: 

        a = int(input("Enter first number :"))
        
        cal = input('Choose opration (+,-,*,/,^ ):') 
        if cal not in ['+', '-', '*', '/', '**']:
            print("Choose valid operator only!")
            continue


        b = int(input("Enter second number :"))

    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue


    if cal == '+':
        print("Answer = ", a + b)
    elif cal == '-':
        print("Answer = ", a - b )
    elif cal == '*':
        print("Answer = ", a * b )
    elif cal == '/' :
        print("Answer ", a / b )
    elif cal == '**':
        print("Answer = ", a ** b )
    else:
        print("Invalid choice ! ")

        
    while True: 
        keep = input("Close Calculator (y/n):").lower() 
        if keep == 'y'or'yes':
            exit("Thanks for using ! ")
        elif keep == 'n' or 'no' or 'not':
            break
        else: 
            print ("Invalid option ")
