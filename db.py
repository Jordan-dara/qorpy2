import pyodbc


'''
datasource.url = jdbc:sqlserver://kronos.csudtdi0cdhj.us-west-2.rds.amazonaws.com;database=Qoovest;encrypt=true;trustServerCertificate=true;
datasource.username = qoovestadminuser
datasource.password = UdBB4p80LFFpV2JbMSqy
'''
connection_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=kronos.csudtdi0cdhj.us-west-2.rds.amazonaws.com;"
    "DATABASE=Qoovest;"
    "UID:qoovestadminuser;"
    "PWD=UdBB4p80LFFpV2JbMSqy;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

def connect_db():
    try:
        connection = pyodbc.connect(connection_str)
        # cursor = connection.cursor

        # cursor.execute("SELECT @@VERSION;")
        # row = cursor.fetchone()
        # print("SQL Server Version: ", row[0])
        return connection

    except Exception as e:
        print("Error connecting to db", str(e))

    # finally:
    #     if 'connection' in locals():
    #         connection.close()