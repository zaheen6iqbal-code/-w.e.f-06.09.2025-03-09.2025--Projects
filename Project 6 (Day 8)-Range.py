while True:
    print("Draw 4 Pattern For Unlocking")
    user=int(input("1 for triangle: \n2 for pyramid: \n3 for square: \n4 for inverted pyramid:")) 
    
    if user==1:        
        x=4
        for i in range(x,0,-1):
            print(" " *(x - i) + "*" *(2*i -1) )
            
    elif user==2:
        x=5
        for i in range(1,x+1):
            print(" " *(x - i) + "*" *(2*i -1) )
     
    elif user==3:
        x=6
        for i in range(1,11):
            print(" + " *10)

    
    elif user==4:
        x=5
        for i in range(x,0,-1):
            print(" " *(x - i) + "*" *(2*i -1) )

    rep=int(input("Press 1 for continue or 0 to break!"))
    if rep==1:
        continue
    
    else:
        print("Thanks")
        break
