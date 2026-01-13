import sqlite3

DB_PATH = "db/database.db"

def run_sql_query(query: str):
    """
    Executes a SQL query and returns results.
    Used by AI to fetch data from database.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute(query)

        # If SELECT query
        if query.strip().lower().startswith("select"):
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            result = [dict(zip(columns, row)) for row in rows]
        else:
            conn.commit()
            result = "Query executed successfully."

        conn.close()
        return result

    except Exception as e:
        return {"error": str(e)}
