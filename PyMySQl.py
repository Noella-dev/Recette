try:
    mydb = pymysql.connect(
        host="localhost",
        user="your_username",
        password="your_password",
        database="your_database",
        port=3306,  # Le port MySQL par défaut dans XAMPP est souvent 3306
        charset='utf8mb4',  # Souvent recommandé pour la gestion des caractères
        cursorclass=pymysql.cursors.DictCursor  # Exemple pour obtenir les résultats sous forme de dictionnaires
    )
    print("Connexion à MySQL établie avec PyMySQL")
    # ... votre code d'interaction avec la base de données ...
except pymysql.Error as e:
    print(f"Erreur lors de la connexion avec PyMySQL : {e}")
finally:
    if mydb and mydb.open:
        mydb.close()
        print("Connexion MySQL fermée avec PyMySQL")
