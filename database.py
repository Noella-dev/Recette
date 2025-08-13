import mysql.connector

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="your_username",
        password="your_password",
        database="your_database",
        port=3306 
    )
    print("Connexion à MySQL établie avec mysql-connector-python")
   
except mysql.connector.Error as err:
    print(f"Erreur lors de la connexion avec mysql-connector-python : {err}")
finally:
    if mydb and mydb.is_connected():
        mydb.close()
        print("Connexion MySQL fermée avec mysql-connector-python")

