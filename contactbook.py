contacts=[]

while True:
    print("\n ---contact book---")
    print("1.Show saved contacts")
    print("2.Add new contact")
    print("3.Delete contact")
    print("4.Search")
    print("5.Exit")

    choice=input("enter your choice:(1-4)")

    if choice=="1":
        if len(contacts)==0:
            print("You have no contacts saved.")
        else:
            for no,contact in enumerate(contacts,start=1):
                print(str(no)+"."+contact["name"]+"-"+contact["phone"])

    elif choice=="2":
        name=input("name:")
        phone=input("phone:")
        contacts.append({"name": name,"phone":phone})
        print("new contact added!")

    elif choice=="3":
        if len(contacts)==0:
            print("No contacts to remove:")
        else:
            for no,contact in enumerate(contacts,start=1):
                print(str(no)+"."+contact["name"]+"-"+contact["phone"])
                contact_num=int(input("which contact to delete?"))
                if 1<=contact_num <= len(contacts):
                    contacts.pop(contact_num-1)
                    print("contact deleted!")
    elif choice=="4":
        if len(contacts)==0:
            print("no contacts to search into.")
        else:
            search=input("enter name to search: ")
            found= False
            for no,contact in enumerate(contacts,start=1):
                if search in contact["name"].lower():
                    print(str(no)+"."+contact["name"]+ "-" + contact["phone"])
                    found= True

            if not found:
                print("No contacts by that name.")

    elif choice=="5":
        print("bye!")
        break

    else:
        print("please enter valid number(1-4)")


            