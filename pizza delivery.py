print("welcome to python pizza store")
size=input("what size do you want s , m , l : ")
pepperoni=input("do you want extra pepproni type y for yes and n for no :")
extra_cheese=input("do you want extra cheese type y for yes and n for no :")
bill=0
if size=="s":
    bill+=100
elif size=="m":
    bill+=200
elif size=="l":
    bill+=300
else:
    print("you have type wrong input")
    
if pepperoni=="y":
        if size=="m":
            bill+=20
        else:
            bill+=30
if extra_cheese=="y":
    bill+=30
    print(f"your final bill is :{bill}")
    