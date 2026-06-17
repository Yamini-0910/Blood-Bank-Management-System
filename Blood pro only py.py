class blood:
    def __init__(self):
        self.donors=[]
        self.receivers=[]
    def add_donor(self,name,age,bloodgrp):
        if age < 18:
            print("Not elliglibe")
        else:
            self.donors.append({
                "name":name,
                "age":age,
                "bloodgrp":bloodgrp
            })
            print("Donor added successfully")
    def add_receiver(self,name,bloodgrp):
        self.receivers.append({
            "name":name,
            "bloodgrp":bloodgrp})
        print("Receiver added successfully")

    def view_donor(self):
        if not self.donors:
            print("No donor available")
        else:
            print("----DONOR LIST----")
            for i in self.donors:
                print("Name:",i['name'])
                print("Age:",i['age'])
                print("Bldgrp:",i['bloodgrp'])
        input("\npress enter to continue")

    def view_receiver(self):
        if not self.receivers:
            print("No Receiver available ")
        else:
            print("----Receiver List----")
            for r in self.receivers:
                print("Name:",r['name'])
                print("bldgrp:",r['bloodgrp'])
        input("\npress enter to continue")
        
    def check_blood(self, bloodgrp):
        for j in self.donors:
            if j ["bloodgrp"] == bloodgrp:
                print("Blood Available")
                return
        print("Blood Not Available")
        input("\npress enter to continue")

    def exit(self):
        print("Thank you")

b=blood()
while True:
    print("1.ADD DONOR")
    print("2.ADD RECEIVER")
    print("3.VIEW DONOR LIST")
    print("4.VIEW RECEIVER LIST")
    print("5.CHECK BLOOD AVAILABILITY")
    print("6.EXIT")

    ch=(input("Enter the choice:"))
    if ch== "1":
        name=input("Enter the name:")
        age=int(input("Enter the age:"))
        bloodgrp=input("Enter the bloodgrp:").upper()
        b.add_donor(name,age,bloodgrp)

    elif ch=="2":
        name=input("Enter the Receiver name:")
        bloodgrp=input("Enter the blooggrp of receiver:").upper()
        b.add_receiver(name,bloodgrp)

    elif ch=="3":
        b.view_donor()

    elif ch== "4":
        b.view_receiver()

    elif ch== "5":
        bloodgrp=input("Enter blood to check:").upper()
        b.check_blood(bloodgrp)

    elif ch=="6":
        b.exit()
        break
    else:
        print("Invalid Choice")


