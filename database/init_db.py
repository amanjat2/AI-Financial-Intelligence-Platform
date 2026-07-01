import mysql.connector

# ============================
# CONNECT TO MYSQL SERVER
# ============================

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="mysql@0955",  
    port=3306
)

cursor = conn.cursor()

# ============================
# CREATE DATABASE
# ============================

cursor.execute("CREATE DATABASE IF NOT EXISTS AI_Finance")

# Select database
cursor.execute("USE AI_Finance")

# ============================
# CREATE TABLE
# ============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS prediction_history(

    id INT AUTO_INCREMENT PRIMARY KEY,

    transaction_text VARCHAR(255),

    predicted_category VARCHAR(100),

    income FLOAT,

    expense FLOAT,

    savings FLOAT,

    financial_health_score FLOAT,

    spending_cluster VARCHAR(100),

    recommendation TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

conn.commit()

print("===================================")
print("AI_Finance Database Ready")
print("Prediction History Table Created")
print("===================================")

cursor.close()
conn.close()