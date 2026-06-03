from db_config import get_connection


sql = ''' 
    INSERT INTO students(name, city, score)
    VALUES (%s,%s,%s)
    RETURNING id 
'''

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(sql,('June', 'Kisumu', 90))
        new_id = cur.fetchone()[0]
        conn.commit()
        print(f"Inserted Student ID = {new_id}")