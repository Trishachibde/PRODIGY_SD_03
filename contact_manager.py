  contact = []

while True:

    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    #  Add Contact
    if choice == "1":
        Name = input("Enter your Name: ")
        PhoneNumber = input("Enter your PhoneNumber: ")
        EmailAddress = input("Enter your Email Address: ")

        contact_data = {
            "Name": Name,
            "PhoneNumber": PhoneNumber,
            "EmailAddress": EmailAddress
        }

        contact.append(contact_data)
        print("Contact added successfully!")

    #  View Contacts
    elif choice == "2":
        if len(contact) == 0:
            print("No contacts available.")
        else:
            for person in contact:
                
                print(f"Name: {person['Name']}")
                print(f"PhoneNumber: {person['PhoneNumber']}")
                print(f"EmailAddress: {person['EmailAddress']}")

    #  Edit Contact
    elif choice == "3":
        found = False
        edit_name = input("Enter name to edit: ")

        for person in contact:
            if person["Name"] == edit_name:
                person["PhoneNumber"] = input("Enter new phone number: ")
                person["EmailAddress"] = input("Enter new email: ")
                print("Contact updated successfully!")
                found = True
                break

        if not found:
            print("Contact not found!")

    #  Delete Contact
    elif choice == "4":
        found = False
        delete_name = input("Enter name to delete: ")

        for person in contact:
            if person["Name"] == delete_name:
                contact.remove(person)
                print("Contact deleted successfully!")
                found = True
                break

        if not found:
            print("Contact not found!")

    #  Exit
    elif choice == "5":
        print("Thank you for using Contact Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
