import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()
cur.execute('SELECT id, Product_Review, Prediction, rowid FROM Remote_User_fraud_prediction ORDER BY id DESC LIMIT 5')
rows = cur.fetchall()
for r in rows:
    print(r)
