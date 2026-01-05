status = int(input("what is your status? = 1 for staff , 2 for customer"))
if status == 1 :
    access = int(input("enter your access level"))
    if access >= 5 :
        print ("access granted")
    else :
        print ("access denied")
else :
    print("staff only")