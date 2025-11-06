a=int(input("what number do you want to check the frequency of?"))
name={"My": 2, "name": 4, "is":2,"Shaurya":2}
print("the original dictionary is:", str(name))
res=0
for key in name:
    if name [key]==a:
        res=res+1
print(res)