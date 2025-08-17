# n= int(input("enter a number: "))
# rev=0
# while n>0:

#     x=n%10
#     rev=rev*10+x
#     n=n//10
# print(rev)    





# n= int(input("enter a number: "))
# rev=0
# org=n
# while n>0:
#     x=n%10
#     rev=rev*10+x
#     n=n//10
# if rev==org:
#     print("palindrom")
# else:
#     print("not palidrome")    
    
    
    
    
# n= int(input("enter number: "))
# if n==0:
#     print("fact is 1")
# if n<0:
#     print("fact does not exist")
# else:
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print(fact)
        
                
                
                
                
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
                    
                    
                    
                    
# l=[1,2,3,4,5,6] 
# n=[0 if i%2==0 else i for i in l]
# print(n)                   





# for i in range(1,6):
#     for j in range(i):
#         print("*",end="")
#     print()    
    
    
    
# for i in range(1,6):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()  
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()            
    
    
    
    
# for i in range(7):   
#     if i==-1 or i==6  :
#         print("*"*6)
#     else:
#         print("*")    
          
              
              
# vowel=("a","e","i","o","u")
# count=0
# n=input("enter a text: ")
# for i in n:
#     if i in vowel:
#         count=count+1
# print(count)    
    
    
    
# str1= str.replace(" ").lower()
# str2=str.replace(" ").lower()


# if len(str1)==len(str2):
#     if sorted(str1)==sorted(str2):
#         print("anagram")
#     else:
#         print("not anagram")
# else:
#     print("not anagram")                
    
    
    
    
    
# num=1
# for i in range(1,5):
#     for j in range(5-i):
#         print("",end=" ")
#     for k in range(i):
#         print(num,end=" ")
#         num=num+1
#     print()            
    
    
    
    
# for i in range(1,6):
#     for j in range(5,5-i,-1):
#         print(j,end=" ")
#     print()    
              
              
              
# a="abcd"
# for i in range(3):
#     for j in range(len(a)):
#         print(a[j],end=" ")
#     print()    
                 
                 
# n= int(input("enter number: "))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c
    
    
    
# s1=input("enter 1st word: ")
# s2=input("enter 2nd word: ")
# if len(s1)==len(s2):
#     if sorted(s1)==sorted(s2):
#         print("anagram")
#     else:
#         print("not anugram")
# else:
#     print("not anugram")                