# for i in range(1,6):
#     for j in range(i):
#         print("*",end="")
#     print()    


# i=1
# while i<=5:
#     j=1
#     while j<=i:
#         print(i,end="")
#         j=j+1
#     print()
#     i=i+1  
    
    
    
# num = int(input("enter a number : "))

# if num<0:
#     print("fact does not exist")
# if num==0:
#     print("fact is 0")
    
# fact = 1
# for i in range(1,num+1):
#     fact= fact*i
# print(fact)
# i=i+1
              
              
              
# a = int(input("enter first number: "))
# b= int(input("enter second number: "))
# operator= input("enter operator: ")

# if operator is "+":
#     print(a+b)
# elif operator is "-":
#     print(a-b)
# elif operator is "%":
#     print(a%b)
# elif operator is "*":
#     print(a*b)
# elif operator is "**":
#     print(a**b)
# elif operator is '/':
#     print(a/b)
# else:
#     print(a//b)     
    
    
    
# year = int(input("enter a year: "))
# if year %4==0:
#     if year %100==0:
#         if year %400==0:
#             print("leap year")
#         else:
#             print("not a leap year")
#     else:
#       print("leap year")
# else:
#     print("not a leap year")      
               
                    
     #append               
# num =[1,2,3,4,5]
# num.append(7)   
# print(num)   

# #insert
# num=[1,2,3,4,5]
# num.insert(1,5)
# print(num)    

# #extend
# num=[1,2,3,4,5]
# num2=[6,7,8,9,10]
# num.extend(num2)
# print(num)  


# num = [3,4,5,6,7,8,9]
# num = [ i for i in num if i%2!=0]
# print(num)



# fruits = ["apple","orange","kiwi","grapes"]
# fruits = [ i for i in fruits if len(i)<5]
# print(fruits)


  
        

        

# l=[1,2,3,4,5,6]
# l.insert(2)

n= [1,2,3,4,5]
n1=[]
i=1
count=0
while i <5:
    if n[i]%2!=0:
        n1.append(n[i])
        count=count+1
    print(n1)
    i=i+1    
        