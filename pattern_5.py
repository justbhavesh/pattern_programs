n=int(input("Enter the number of rows: "))   
for i in range(1,n+1):   
    for j in range(1,n+1):   
        print(chr(64+j),end=" ")   
    print()   


#==========OUTPUT:=========#
'''
Enter the number of rows: 11
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 
A B C D E F G H I J K 

'''
