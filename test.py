# num= int(input("enter number: "))
# if num%2==0:
#     print("even number")
# else:
#     print("odd number")  
    
    
    
    
# num = int(input("enter number: "))
# if num==0:
#     print("fact is 0")
# elif num<0:
#     print("fact does not exist")
# else:
#     fact=1
#     for i in range(1,num+1):
#         fact=fact*i
#     print(fact)





# num= int(input("enter number: "))
# if num<2:
#     print("prime does not exist")
# elif num%2==0:
#     print("not a prime number")
# else:
#     print("prime number")        
        
              
        
            
# n=123
# rev=0
# while n>0:
#      x= n%10
#      rev= rev*10+x
#      n=n//10 
# print(rev)   




# num = int(input("enter number: "))
# rev=0
# orginal=num
# while num>0:
#     x=num%10
#     rev=rev*10+x
#     num=num//10
# if rev==orginal:
#     print("palindrome")
# else:
#     print("not palindrome")    
      
            
# n= int(input("enter number: "))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")
                
# n= [1,2,3,4]
# sum= 0
# for i in range(n):
#     sum=sum+i
# print(sum)
          
       
# n= int(input("enter number: "))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#     print("perfect number")
# else:
#     print("not perfect")            
 
                
# a=0
# b=1
# n= int(input("enter number: "))
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b
           

# numbers = [10, 50, 20, 40, 30]

# smallest = numbers[0]  # Assume the first number is the smallest

# for num in numbers:
#     if num < smallest:
#         smallest = num

# print("Smallest number:", smallest)
           

# def armstrong(n):
#     a=n
#     sum=0
#     l=len(str(n))
#     while n>0:
#         x=n%10
#         sum=sum+x**l
#         n=n//10
#     if sum==a:
#         print("armstrong")
#     else:
#         print("not armstrong")    
# armstrong(153)        
        
        
         
# s=input("enter text").replace(" ","").lower()
# print(s)
# l=len(s)
# for i in range(l//2):
#     if s[i]!=s[-(i+1)]:
#         print("not palidrome")
#         break
# else:
#     print("palidrome")    


    
# s=input("enter text").replace(" ","").lower()
# print(s)
# l=len(s)
# i=0
# while (i<l//2):
#     if s[i]!=s[-(i+1)]:
#         print(" not palindrome")
#         break
#     i=i+1
# else:
#     print("palidrome")    

# def multi(n):
#     for i in range(1,11):
#         print(f"{i}*{n}={i*n}")
# multi(2)        
        
# def num(n):    
#     for i in range(200,300):
#         if n%i==0 and i==n%i==0:
#             print(f"")
            
        
   
     
     

# for i in range(200,301):
#     k=str(i)
#     if int (k[0]) %2==0:
#         if int (k[1])%2==0:
#             if int(k[2])%2==0:
#                 print(k[0],k[1],k[2])
                
                  
        
# n= int(input("enter number: "))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c        
                
   
# def fib(n):
    
#      if n==0:
#         return 0
#      elif n==1:
#         return 1
#      else:n==2
#      return  fib(n-1)+fib(n-2)
# x=fib(5) 
# print(x) 
# for i in range(x+1):
#     print(fib(i),end="")
  
# def sum(n):
#     if n==0:
#         return 0
#     else:
#         return n%10+sum(n//10)
# x=sum(12345)
# print(x)    
  
    
# s=[1,2,3,2,1]
# l=len(s)
# for i in range(l//2):
#     if s[i]!=s[-(i+1)]:
#         print("not palidrome")
#         break
# else:
#     print("palindrome")




# vowels=["a","e","i","o","u"]
# count=0
# n= input("enter text: ")
# for i in n:
#     if i in vowels:
#      count=count+1
# print(count)





# print("enter the sides of a triangle: ")
# a=int(input ("enter the first side:"))
# b=int(input ("enter the second side:"))
# c=int(input ("enter the third side:"))
# if(a==b==c):
#     print("equilateral triangle")
# elif((a==b and a!=c) or (b!=a and b==c) or (c!=b and c==a)):
#     print("isosceles triangle")
# else:
#     print("scalene triangle")



# n=int(input("enter a number: "))
# if n==1:
#       print("monday")
# elif n==2:
#       print("tuesday")
# elif n==3:
#       print("wednesday")
# elif n==4:
#       print("thusday")
# elif n==5:
#       print("friday")
# elif n==6:
#       print("saturday")
# elif n==7:
#       print("sunday")  
# else:
#     print("invalid")                           


# s=input("enter a text: ")
# if s.isupper():
#     print("text is lower")
# elif s.islower():
#     print("text is upper")
# else:
#     print("mixed")       
    
   
                
                
# vowels=("a","e","i","o","u")
# count=0
# unique=[]
# n= input("enter a text: ")
# for i in n:
#     if i in vowels:
#         count=count+1
#         if i not in unique:
#             unique.append(i)
# print(count)
# print(unique)
# print(len(unique))            

       
        
# for i in range(1,6):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()        



# for i in range(5):
#     for j in range(5):
#         if i==j or i+j==4:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()        
            
            
# for i in range(7):
#      if i==0 or i==7 or i==3:
#          print("*" *5)
#      else:
#          print("*"+" "*3+ "*")  
         
         
# for i in range(5):
#      for j in range(5):
#          if   i==j and i<=4 or i==j and i<=5//2 :
#              print("*",end=" ")
#          else:
#              print(" ",end=" ")
#      print()    
            
# for i in range(5):
#     for j in range(5):
#         if i==j+1 or i+j==3 or i-j==i-0 :
#             print("*",end="") 
#         else:
#             print(" ",end="")
#     print()                           
           
  
# add= lambda x,y:x+y
# print(add(1,3))


# num=[1,2,3,4,5,6,7,8]
# even=list(filter(lambda x:x%2==0,num))
# print(even)
    
# num=[1,2,3]
# square=list(map(lambda x:x*2,num))
# print(square)
          

# from functools import reduce
# n=[1,2,3,4]
# reduce=reduce(lambda x,y:x*y,n)
# print(reduce)

# l=4
# b=8    
# def calucate_rect_area(a,b):
#     area=a*b
#     print(area)
# calucate_rect_area(l,b)  




# def multi(n):
#     for i in range(1,11):
#         multi=i*n
#         print(f"{i}*{n}={i*n}")
# multi(5)         
    
# n=int(input("enter number: "))    
# def product(a):
#     s=0
#     a1=a
#     while a>0:
#         x=a%10
#         s=s+x
#         a=a//10
#     print(f"product of {a1}={s}")
# product(n)        
    
        
#count fun= it return the no of times a specified value appears in strings      
    
    
# n=input("enter a string: ")
# vowels=["a","e","i","o","u"]
# for i in n:
#     s=["*" if i in vowels else i for i in n]
# print(s)   



# num= int(input("enter a number: "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
# if sum==num:
#         print("perfect number")
        
# else:
#     print("not perfect")        
         
        
        
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# num= int(input("enter number: "))
# if num<0:
#     print("fact does not exist") 
# else:
#     print(factorial(num))  
  
         
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# num = int(input("enter number: "))
# if num<0:
#     print("fact does not exist")
# else:
#     print(factorial(num))        
       
       
 
   
def palindrome(n):
    rev=0
    orginal=n
    while n>0: 
        x=n%10
        rev=rev*10+x
        n=n//10
    if orginal==rev: 
        print("palindrome") 
    else:
        print(" not palindrome") 
n= int(input("enter a number"))
palindrome(n)
       
        

         
        

       
         
        

    
    

    

    
    
    
            

     
            