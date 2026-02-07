#Student Personal Record Management System

def authorized():
    username = input("Username: ")
    password = input("Password: ")
    
    if(username=="VedantJ007" and password=="IamVedant"):
        print("Authorization Successful.")
    else: 
        print("Authorization Failed. Exiting...")
        exit(1)
    
if (authorized()):
    while True:
        print("\n\t**Student Personal Record Management System**\n")
        print("1. Add Student Details\n")
        print("2. Find Student Details\n")
        print("3. Delete Student Details\n")
        print("4. Update Student Details\n")
        print("5. View Student Records\n")
        print("6. Exit\n")