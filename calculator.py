a = int(input("Enter 1st number:-"))
b = int(input("Enter 2nd number:-"))
add = a+b
sub = a-b
mult = a*b
div = a/b
d = print('''Available operation inputs :-
1 for addition
2 for subtraction
3 for multiplication
4 for division''')
c = int(input("Enter your operation input:-"))
if c==1:
    print("a+b",add)
elif c==2:
    print("a-b",sub)
elif c==3:
    print("a*b",mult)
elif c==4:
    print("a/b",div)
else:
    print("Wrong operation input, try again")