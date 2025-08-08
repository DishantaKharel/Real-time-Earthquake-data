import psycopg2


def load_to_postgres(data, conn_params):

    conn = psycopg2.connect(**conn_params)
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS earthquakes_data (
        time BIGINT, place TEXT, magnitude FLOAT, latitude FLOAT, 
        longitude FLOAT, depth FLOAT
        );""")

    cursor.execute("TRUNCATE TABLE earthquakes;")

    for row in data:
        cursor.execute("""INSERT INTO earthquakes_data VALUES (%s, %s, %s, %s, %s, %s)""",
                       (row['time'], row['place'], row['magnitude'], row['latitude'],
                        row['longitude'], row['depth']))
        
    conn.commit()
    cursor.close()
    conn.close()