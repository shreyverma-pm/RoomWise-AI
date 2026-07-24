import sqlite3


connection = sqlite3.connect(
    "database/interior_company_catalog.db"
)

cursor = connection.cursor()


cursor.execute(
    "SELECT DISTINCT category FROM catalog"
)


categories = cursor.fetchall()


for category in categories:
    print(category[0])


connection.close()