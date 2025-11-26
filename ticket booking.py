age = int(input("enter your age: "))
ticket = input("enter 0 for true and 1 for false")
flag = bool(ticket)
if age > 18:
    print("you can watch the movie")
    if ticket == True :
        print("you can go inside")
elif age < 15:
    print("you can watch the movie with your parents")
else :
    print("not allowed")
