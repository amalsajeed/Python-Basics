#pattern priting right angle 
#check the given string is palindrome
#remove all element froem set
              


# s=input("enter text: ").replace(" ","").lower()
# print(s)
# l=len(s)
# for i in range(l//2):
#      if s[i]!=s[-(i+1)]:
#          print("not palidrome")
#          break
# else:
#      print("palidrome") 
     
     
     
     
# s={1,2,3,4,5,6}
# s.clear()
# print(s)

     
     
     
# for i in range(1,6):
#      for j in range(i):
#          print("*",end="")
#      print()        
     
for i in range(1,6):
     for j in range(6):
          if i+j==i-j:
            print("*",end="")
     print()     
          
