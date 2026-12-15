
n=int(input("Enter the number of rows: ")) 
for i in range(1,n+1):   
    for j in range(1,n+2-i):   
        print(n+1-j,end=" ")   
    print()  




#+++++++++++++++ Output: +++++++++++++++#
'''
Enter the number of rows: 11

11 10 9 8 7 6 5 4 3 2 1 
11 10 9 8 7 6 5 4 3 2 
11 10 9 8 7 6 5 4 3 
11 10 9 8 7 6 5 4 
11 10 9 8 7 6 5 
11 10 9 8 7 6 
11 10 9 8 7 
11 10 9 8 
11 10 9 
11 10 
11 

'''