while True:
    option=input("(1)Donate? (2)See statistics")



    if option=="1":
        cointypeloop=True
        bagloop=True
        wrong=0
        while True:
            name=input("enter your name").replace(" ", "")
            let_check= any(i.isalpha() for i in name)
            if let_check:
                break

        name="name: " + name
        print(name)
        coin={  #coin  #value #weight
            "£2": [200, 10, 12.00],
            "£1": [100, 20, 8.75],
            "50p": [50, 20, 8.00],
            "20p": [20, 50, 5.00],
            "10p": [10, 50, 6.50],
            "5p": [5, 100, 3.25],
            "2p": [2, 50, 7.12],
            "1p": [1, 100, 3.56],
            }


        while cointypeloop==True:
            coin_type=input("select coin type")
            coin_type=coin_type.replace(" ","")
            coin_type=coin_type.lower()
            if coin_type in coin:
                cointypeloop=False
            else:
                cointypeloop=True
        print(coin[coin_type][0])
        coin_weight=coin[coin_type][1]*coin[coin_type][2]


        while bagloop==True:
            check_weight=input("enter weight")
            check_weight=check_weight.lower()
            check_weight=check_weight.replace("g", "")
            if check_weight.isdigit():
                check_weight=int(check_weight)
                if check_weight==coin[coin_type][1]*coin[coin_type][2]:
                    print("coin type is valid")
                    bagloop=False
                else:
                    add_weight=coin_weight-check_weight
                    if add_weight>0:
                        print("You need to add", add_weight)
                        wrong=wrong+1
                    else:
                        print("You need to remove", add_weight)
                        wrong=wrong+1
            else:
                bagloop=True


        timeswrong=(wrong/(wrong+1))
        donation=coin[coin_type][0]*coin[coin_type][1]
        f=open("donations.txt", "r")
        lines=f.read().split(",")
        if name not in lines:
            f=open("donations.txt", "a")
            f.write(",")
            f.write("\n -----------------------------\n,")
            f.write(name)
            f.write(",")
            f.write("amount donated: ")
            f.write(str(donation))
            f.write(",accuracy percentage: ")
            f.write(str(timeswrong))
        elif name in lines:
            listname=(lines.index(name))
            lines[listname+1]=lines[listname+1].replace("amount donated: ", "")
            lines[listname+2]=str(lines[listname+2]).replace("accuracy percentage: ", "")
            timeswrong=str((timeswrong+float(lines[listname + 2])) / 2)
            current_donations=lines[listname + 1]
            current_donations=int(current_donations)
            total_donation=current_donations + donation
            total_donation=str(total_donation)
            lines[listname +1]="amount donated: "+total_donation
            lines[listname +2]="accuracy percentage: "+timeswrong
            lines=",".join(lines)
            f=open("donations.txt", "w")
            f.write(str(lines))
        break



    elif option == "2":
        f=open("donations.txt", "r")
        lines=f.read().split(",")
        print("Number of donators:", (1+len(lines))/4)
        print("\n -----------------------------\n")
        for i in lines:
            print(i)
        break