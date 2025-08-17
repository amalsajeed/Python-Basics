# n= int(input("enter a number: "))
# if n%2==0:
#     print("even number")
# else:
#     print("odd number")    
    
    
    
    
# n= int(input("enter a number: "))
# if n==0:
#     print("fact is 1")
# elif n<0:
#     print("fact does not exist")
# else:
#     fact=1
#     for i in range(1,n+1):
#      fact=fact*i
# print(fact)            
    
    
    
    
# n= int(input("enter number: "))
# if n<2:
#     print("prime number does not exist")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             print("not a prime number")
#             break
#     else:
#         print("prime number")    
    


# n= int(input("enter a number: "))
# rev=0
# while n>0:
#     x=n%10
#     rev=rev*10+x
#     n=n//10
# print(rev)



# n= int(input("enter number: "))
# rev=0
# org=n
# while n>0:
#     x=n%10
#     rev=rev*10+x
#     n=n//10
# if org==rev:
#     print("palindrome")
# else:
#     print("not palindrome")   


# n= int(input("enter a number: "))
# for i in range(1,11):
#     print(f"{i}*{n}={i*n}") 
    
                
                
                
# n= int(input("enter a number: "))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#     print("perfect number")
# else:
#     print("not perfect number")            
                       
                       
                       
# n= int(input("enter a number: "))
# a=0
# b=1     
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c       



# n=int(input("enter a number: "))
# sum=0
# orginal=n
# l=len(str(n))
# while n>0:
#     x=n%10
#     sum=sum+x**l
#     n=n//10
# if sum==orginal:
#     print("armstrong")
# else:
#     print("not armstrong")    



# for i in range(1,6):
#     for j in range(i):
#         print("*",end="")
#     print()      
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()        
    
# for i in range(1,6):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()       
        
        
        
# l= [1,2,3,4,5,6]
# n=[0 if i%2==0 else i for i in l]
# print(n)
     
     
     
# import math
# print(math.factorial(5)) 
  
  
# from math import factorial
# print(factorial(6))   




# import math
# print(math.sqrt(9))  


# from math import sqrt,factorial
# print(sqrt(6))
# print(factorial(7))     



# import math as amal
# print(amal.sqrt(10))



# import random
# print(random.random())
# print(random.randint(1,3))
# print(random.randrange(1,7))




from h import add
add(3,4)