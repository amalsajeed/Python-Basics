#ALPHABET PATTERN PRINTING

#LETTER A


# for i in range(5):
#     for j in range(5):
#         if i==0 and j==2:
#             print("*",end="")
#         elif i==1 and (j==1 or j==3):
#             print("*",end="")
#         elif i==2 and (j==0 or j==1 or j==2 or j==3 or j==4):
#             print("*",end="")
#         elif i==3 and (j==0 or j==4):
#             print("*",end="")
#         elif i==4 and (j==0 or j==4):
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()                            
    
    
    
for i in range(5):
    for j in range(5):
        if i==0 and (j==0 or j==1 or j==2 or j==3):
            print("*",end="")
        elif i==1 and (j==0 or j==4):
            print("*",end="")
        elif i==2 and (j==0 or j==1 or j==2 or j==3):
            print("*",end="")
        elif i==3 and (j==0 or j==4):
            print("*",end="")
        elif i==4 and (j==0 or j==1 or j==2 or j==3):
            print("*",end="")
        else:
            print(" ",end="")
    print()                                
    
    
    
    
for i in range(5):
    for j in range(5):
        if i==0 and (j==1 or j==2 or j==3 or j==4):
            print("*",end="")
        elif i==1 and j==0:
            print("*",end="")
        elif i==2 and j==0:
            print("*",end="")
        elif i==3 and j==0:
            print("*",end="")
        elif i==4 and (j==1 or j==2 or j==3 or j==4):
            print("*",end="")
        else:
            print(" ",end="")
    print()                                
    
    
    
for i in range(5):
    for j in range(5):
        if i==0 and (j==0 or j==1 or j==2 or j==3):
            print("*",end="")
        elif i==1 and (j==0 or j==4):
            print("*",end="")
        elif i==2 and (j==0 or j==4):
            print("*",end="")
        elif i==3 and (j==0 or j==4):
            print("*",end="") 
        elif i==4 and (j==0 or j==1 or j==2 or j==3):
            print("*",end="")
        else:
            print(" ",end="")             
    else:
        print()                      