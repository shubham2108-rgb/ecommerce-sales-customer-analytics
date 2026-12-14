
import pymysql

try:
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="Shubham@123",
        database="ecommerce_analytics",
        port=3306
    )

    print("MySQL connection successful!")

    connection.close()

except Exception as e:
    print("Connection failed:", e)
