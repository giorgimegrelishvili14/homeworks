# 1.დავალება

n = int(input("შეიყვანე რიცხვი"))
s = 0 

for i in range(n):
    s += i

print(s)
 

# 2.დავალება

n = int(input("შეიყვანე რიცხვი"))

while n > 0 :
    print(n)
    n -= 1
   

# 3.დავალება

s=56
while True:
    n = int(input("გამოიცანი რიცხვი"))
    if n == s:
        break


print("შენ გამოიცანი რიცხვი")


# 4.დავალება
total_sum = 0

while True :
    n = (input("ჩაწერე რიცხვი"))
    if n == "sum" :
        break

    n = float(n)

    if n > 0 :
        total_sum += n 

print("დადებითი რიცხვების ჯამია:" , total_sum)


    

