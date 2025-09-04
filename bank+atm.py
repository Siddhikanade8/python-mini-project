import pymysql as ab
import random
import uuid
from decimal import Decimal
conn=ab.connect(host='localhost',user='root',password='root',database='bank')
mycursor=conn.cursor()
#print("connection done successfullyyy")

# mycursor.execute("CREATE DATABASE bank")
# print("database created successfully..")

#table-1 admin
# mycursor.execute("""CREATE TABLE admin(
#                 Admin_id bigint auto_increment key,
#                 First_name varchar(50), 
#                 Last_name varchar(50),
#                 Password varchar(50) unique key
#     )
# """)
# print("Admin table created successfully..")
#----------------------------------------------------------------------------------------
#table-2 user
# mycursor.execute("""CREATE TABLE user(
#                 User_id bigint auto_increment key ,
#                 First_name varchar(50) , 
#                 Last_name varchar(50) , 
#                 Balance bigint ,
#                 Password varchar(10) unique key , 
#                 Account_no bigint unique key
#     )
# """)
# print("User table created syccessfully..")
#----------------------------------------------------------------------------------------
#table-3 history
# mycursor.execute("""CREATE TABLE history(
#                 Id bigint,
#                 First_name varchar(50), 
#                 Last_name varchar(50), 
#                 Trans_type varchar(100), 
#                 Trans_amount bigint,
#                 Account_no bigint,
#                 Balance bigint
#     )
# """)
# print("history table created successfully..")
#-------------------------------------------------------------------------------------------
# mycursor.execute("""INSERT INTO admin(First_name,Last_name,Password)VALUES
#                 ("Siddhi","Kanade","123456")
# """)
# conn.commit()
# print("Data Record Successfully..")
#-------------------------------------------------------------------------------------------

def generate_unique_id():
    return str(uuid.uuid4())

def generate_unique_account_number():
    return random.randint(10000,99999999999)

#function for admin login()
def admin_login():
    print("***welcome to admin panel***")
    admin=int(input("Enter admin_id :- "))
    password=int(input("Enter admin_password :- "))
    
    mycursor.execute("SELECT*FROM admin WHERE Admin_id=%s AND Password=%s",(admin,password))
    admin=mycursor.fetchone()
    if admin:
        print("admin login successfully..")
    else:
        print("wrong details..")
    
    
#function for admin creation()
def admin_creation():
    print("***welcome to admin creation panel***")
    F_name=input("Enter your first_name :- ")
    l_name=input("Enter your last_name :- ")
    password=int(input("Enter your password :- "))
    
    mycursor.execute("""INSERT INTO admin(First_name,Last_name,Password) VALUES (%s,%s,%s)""",(F_name,l_name,password))
    conn.commit()
    print("Admin created successfully..")

   
    
#function for user login()
def user_login():
    print("***welcome to user login panel***")
    
    
#function to user creation()
def user_creation():
    print("***welcome to user creation panel***")
    F_name=input("Enter your first_name :- ")
    l_name=input("Enter your last_name :- ")
    balance=int(input("Enter your amount to create account :- "))
    password=int(input("Enter your password :- "))
    acc_no=generate_unique_account_number()
    mycursor.execute("""INSERT INTO user(First_name,Last_name,Balance,Password,Account_no) VALUES (%s,%s,%s,%s,%s)""",(F_name,l_name,balance,password,acc_no))
    conn.commit()
    print("user created successfully..")
    
#function to display all user()
def display_all_user():
    print("***welcome to display all user panel***")
    
#function to deposite()
def deposite():
   print("--welcome to deposite panel--")
   
   mycursor.execute("SELECT balance FROM user WHERE user_id = %s",([0]))
   balance1=mycursor.fetchone()[0]
   userdeposite=Decimal(input("Enter Amount to Deposite : "))
   if userdeposite > 0:
        new_balance=Decimal(balance1 + userdeposite)
        update_balance([0],new_balance)
        print(f"Amount deposited Sucessfully.... New Balance : {new_balance:.2f}")
        update_transaction_history([0], "Deposited successfully", userdeposite)
   else:
       print("Invalid amount")
    
#function to withdraw()
def withdraw():
    print("--welcome to withdraw panel--")
    
#function to check_balance()
def check_balance():
    print("--welcome to check_balance panel--")
    
#function for trans-history()
def trans_history():
    print("--welcome to trans-history panel")

    
#function for update_user()
def update_transaction_history():
    print("--welcome to update_transaction_history panel--")
    
#function for delete user()
def delete_user():
    print("--welcome to delete_user panel--")
    
#function to update the balance
def update_balance():
    print("--welcome to update panel--")
    
#---------------------------------------------------------------------------------------------

while True:
    print("                           ")
    print("Welcome to SBI Bank")
    print("                           ")
    print("1. --Admin-- ")
    print("2. --User-- ")
    print("3. --Exit-- ")
    print("                            ")
    choose=int(input("Enter your option :- "))
    
    if choose==1:
        print("****ADMIN PANEL****")
        print("1.--Login Now--")
        print("2.--Exit--")
        
        admin_choose=int(input("Enter Choice :- "))
        
        #admin login
        if admin_choose==1:
            print("--------- ADMIN LOGIN PANEL --------")
            admin_login()
            while True:
                print("-----------SELECT YOUR CHOICE -----------")
                print("1. CREATE ADMIN ACCOUNT")
                print("2. CREATE USER ACCOUNT")
                print("3. UPDATE USER DETAILS")
                print("4. DELETE USER ACCOUNT")
                print("5. DISPLAY ALL USER DETAILS")
                print("6. EXIT")
                
                admin_choose = int(input("Enter Choice :- "))
                
                if admin_choose == 1:
                    admin_creation()
                elif admin_choose == 2:
                    user_creation()
                elif admin_choose== 3:
                    update()
                elif admin_choose == 4:
                    delete_user()
                elif admin_choose == 5:
                    display_all_user()
                elif admin_choose == 6:
                    print("!! Thank you !!")
                    break
                else:
                    print("Invalid Selection")
                    
        elif admin_choose==2:
            print("---exit---")
            break
    
    elif choose==2:
        print("-------- USER LOGIN PANAL --------")
        user_login()
        while True:
            print("------------- SELECT YOUR CHOICE --------------")
            print("1. DEPOSITE")
            print("2. WITHDRAW ")
            print("3. CHECK BALANCE ")
            print("4. HISTORY TRANSACTION ")
            print("5. EXIT ")
            
            user_choose =int(input("Enter Your Choice :"))
            if user_choose == 1:
                deposite()
            elif user_choose == 2:
                withdraw()
            elif user_choose == 3:
                check_balance()
            elif user_choose == 4:
                trans_history()
            elif user_choose == 5:
                print(" *** Thank you ***")
                break
            else:
                print(" invalid selection ")
    elif user_choose == 2:
        print("--exit--")
        break
        
                
            
            
            
        
        

