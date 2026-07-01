import mysql.connector


def get_connection():

    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="mysql@0955",     # Replace with your MySQL password
        database="AI_Finance",
        port=3306
    )


# =============================================
# SAVE PREDICTION
# =============================================

def save_prediction(
        transaction_text,
        predicted_category,
        income,
        expense,
        savings,
        financial_health_score,
        spending_cluster,
        recommendation):

    conn = get_connection()

    cursor = conn.cursor()

    sql = """
    INSERT INTO prediction_history
    (
        transaction_text,
        predicted_category,
        income,
        expense,
        savings,
        financial_health_score,
        spending_cluster,
        recommendation
    )

    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s)

    """

    values = (

        transaction_text,
        predicted_category,
        income,
        expense,
        savings,
        financial_health_score,
        spending_cluster,
        recommendation

    )

    cursor.execute(sql, values)

    conn.commit()

    cursor.close()
    conn.close()


# =============================================
# GET HISTORY
# =============================================

def get_prediction_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM prediction_history
        ORDER BY created_at DESC
        """
    )

    rows = cursor.fetchall()

    columns = [i[0] for i in cursor.description]

    cursor.close()

    conn.close()

    return rows, columns