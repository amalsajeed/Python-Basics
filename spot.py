# n=[1,2,3,4,5]
# sum=0
# for i in n:
#     sum=sum+i
# print(sum)    




# num = int(input("enter number: "))
# rev=0
# while num>0:
#     x=num%10
#     rev=rev*10+x
#     num=num//10
# print(rev)    



# num= int(input("enter number: "))
# rev=0
# copy=num
# while num>0:
#     x=num%10
#     rev=rev*10+x
#     num=num//10
# if copy==rev:
#     print("palidrome")
# else:
#     print("not palidrome")    

        
    
# l= [1,2,3,4,5,6]  
# n=[0 if i%2==0 else i for i in l] 
# print(n)




# def prime(n):
#     if n < 2:
#      print("prime number does not exist")
#     else:
#      for i in range(2,n):
#          if n%i==0:
#              print("not a prime number")
#              break
#      else:

#          print("prime number") 
# prime(9)         
    
    
# x=10
# def fun(x):
#     print(x)
# fun(x)    
           
          
# def num():
#     global x
#     x=10
#     print(x)
# num() 
# print(x)           




# def area(r):
    
#     pi=3.14
#     return pi*r*r
# x=area(3)
# print(x)



# def palindrome(n):
#     rev=0
#     orginal=n
#     while n>0:
#         x=n%10
#         rev=rev*10+x
#         n=n//10
#     if orginal==rev:
#         print("palidrome")
#     else:
#         print("not palidrome") 
# palindrome(121)               
        
    
    
# def fact(n):
#     if n<0:
#         return 0
#     if n==0:
#         return 1
#     else:
#         return n*fact(n-1)
# x=fact(6)
# print(x)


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
# armstrong(121)                


      
# for i in range(1,5):
#     for j in range(i):
#         print("*",end="")
#     print()           
            
            
# for i in range(1,6):
#      for j in range(5-i):
#          print("",end=" ")
#      for k in range(i):
#          print("*",end=" ")
#      print() 
    
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()        
                     
                     
# for i in range(1,6):
#     for j in range(i):
#         print(j,end="")
#     print()           
    
    
# i=1
# while i<=5:
#     j=1
#     while j<=i:
#         print("*",end="")
#         j=j+1
#     print()
#     i=i+1    
        
        
    
    
# for i in range(7):
#     if i==0 or i==6:
#         print("*" *5)
#     else:    
#         print("*"+" "*3+ "*")    
        
       
                
# for i in range(7):
#      if  i==0 or i==4:
#          print("*" *6)
#      else:    
#          print("*"+" "*5+ "*")  
         
         
           
# a="abcd"                      
# for i in range(3):
    
#     for j in range(len(a)):
#         print(a[j],end=" ")
#     print()    
           
                              
# a="1234"                             
# for i in range(3):
#     for j in range(len(a)):
#         print(a[j],end=" ")
#     print() 
    
    
# a="54321"   
# for i in range(1,6):
#     for j in range(5,-1):
#         print("",end="")
#     for k in range(i):
#         i=i+1
#         print(j,end="")
#     print()           
                                     
                                     
for i in range(1,6):
      for j in range(5,5-i,-1):
          print(j,end=" ")
      print() 
    
num=1 
for i in range(1,5):
     for j in range(5-i):
         print("",end=" ")
     for k in range(i):
         print(num,end=" ")
         num=num+1
     print()                                                   
    
    
 
            
    
# for i in range(7):
#       if  i==0 or i==3 or i==6:
#           print("*" *6)
#       else:    
#          print("*"+" "*5+ "*")  
                
        
    
    
    
