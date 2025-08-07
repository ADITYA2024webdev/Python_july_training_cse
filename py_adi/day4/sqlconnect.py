import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="roottoor",
    database="aditya_cse"
)
print(mydb)

cursor=mydb.cursor()
# mycursor.execute("SELECT * from user")
# myresult=mycursor.fetchall()
# for x in myresult:

#     print(x)

# mycursor=mydb.cursor()
# mycursor.execute("SELECT * from hobbies")
# myresult=mycursor.fetchall()
# for x in myresult:

# #     print(x)
# import mysql.connector

# Connect to MySQL database
# conn = mysql.connector.connect(
#     host="localhost",        # or your DB server IP
#     user="root",
#     password="roottoor",
#     database="aditya_cse"
# )

# cursor = mydb.cursor()
# # id=input(" enter id:")
# # name=input(" enter name:")
# email =input(" enter email")
# # phoneno= input(" enter phoneno:")
# # password=input(" enter password:")

# # check_query = "SELECT * FROM user WHERE email = %s"
# cursor.execute(f"SELECT * FROM user WHERE email = '{email}'")

# result = cursor.fetchall()
# if result:
#     print("Email already exists")
# else:
#     print ("Email does not exist")

        


# # if result:
# #     print("❌ Email already exists in the database.")
# # else:
# #     # Insert data
# #     insert_query = "INSERT INTO user (id, name, password, phoneno, email) VALUES (%s, %s, %s, %s, %s)"
# #     values = (id, name, password, phoneno, email)
    
# #     cursor.execute(insert_query, values)
      
# #     print("✅", cursor.rowcount, "record inserted.")
# # insert_data (id,name,email,phoneno,password)

# # Insert data
# # cursor.execute("INSERT INTO user (name, age) VALUES (%s, %s)", ("alice", 25))
# # cursor.execute("INSERT INTO user (name, age) VALUES (%s, %s)", ("boby", 45))
# # sql="insert into user (id,name,password,phoneno,email) values (%s,%s,%s,%s,%s)"
# # val = ( id,name,password,phoneno,email )
# # cursor.execute(sql,val)



# mydb.commit()
# cursor.close()
# mydb.close()
# print(result)
# # print(cursor.rowcount,"record inserted.")
# id = input("Enter your ID: ")
# name = input("Enter the new name: ")

user_id = input("Enter the ID of the user to update: ")
new_name = input("Enter the new name: ")

# Update query
update_query = "UPDATE user SET name = %s WHERE id = %s"
values = (new_name, user_id)

# Execute and commit the update
cursor.execute(update_query, values)
mydb.commit()

# Check if any row was updated
if cursor.rowcount > 0:
    print(f"✅ Updated name to '{new_name}' for user with ID {user_id}.")
else:
    print(f"❌ No user found with ID {user_id}.")
    



updatenamebyid(id, name)

# Close connections
cursor.close()
mydb.close()
# print(cursor.rowcount,"record updated.")