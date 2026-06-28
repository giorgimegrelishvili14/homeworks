
# 2.დავალება(1)


num_list = [44, 23, 11, 8, 20, 56, 33, 55]

number=float(input("enter a number"))

if number in num_list :
  print(" the number is in list ")
else: 
  print("the number is not in list")


# 2.დავალება(2)

number=int(input("eneter an integer"))

if number % 2 == 0 :
  print("the number is even")
else :
  print("the number is odd")


# 2.დავალება(3)

st1=input("ჩაწერეთ სიტყვა-")
st2=input("ჩაწერეთ სიტყვა-")

if st1 is st2 :
  print("same object")
else : 
  print("different objects")

# 2.დავალება(4)

num_list= [44, 23, 11, 8, 20, 56, 33, 55]

x=float(input("შეიტანე რიცხვი"))

if  num_list[2]< x < num_list[-1] :
    print ("More than list elements")
elif  x == num_list[5] :
    print("equal")
else: 
    print("None of the conditions were met")


