x=int(input("Enter number of rows:"))
y=1
for i in range(x):
    for j in range(x):
        if j<=i:
            print(y,end=" ")
            y=y+1
    print()