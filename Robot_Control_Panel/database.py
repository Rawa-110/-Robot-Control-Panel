import sqlite3



def save_command(command):

    con = sqlite3.connect("robot.db")

    cur = con.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS commands(
    id INTEGER PRIMARY KEY,
    command TEXT
    )
    """)


    cur.execute(
    "INSERT INTO commands(command) VALUES(?)",
    (command,)
    )


    con.commit()

    con.close()