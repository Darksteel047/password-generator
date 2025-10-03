def gen_password(length,characters):
    x=int(length)
    if x<=0:
        return "Enter a valid length"
    map={
    "A":"ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "a":"abcdefghijklmnopqrstuvwxyz",
    "1":"0123456789",
    "@":"!@#$%^&*()"}
    pool=""
    for i in characters:
        if i in map:
            pool+=map[i]
        else:
            return "Invalid symbol"
    if pool=="":
        return "Enter valid sets"
    import random
    count=0
    password=""
    while (count<length):
        y=random.choice(pool)
        password+=y
        count+=1
    return password
        
l=int(input("Enter the password length: "))
elements=input("Enter the password elements A for uppercase a for lowercase 1 for numbers @ for symbols, eg. Aa,A@1,Aa@1: ")
result=gen_password(l,elements)
if result.startswith("Invalid") or result.startswith("Enter"):
    print(result)
else:
    print("Your password is:",result)
