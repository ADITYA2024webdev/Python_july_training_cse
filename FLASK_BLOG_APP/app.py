from flask import Flask, request,jsonify
from flask_mysqldb import MySQL

app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'roottoor'
app.config['MYSQL_DB'] = 'aug_cse'

mysql = MySQL(app)

# @app.route("/")
# def index():
#     return "Hello, World!"

# @app.route("/insertdata", methods=['POST'])
# def insert():
#     json=request.get_json()
#     title =json.get('title')
#     content = json.get('content')
#     cur = mysql.connection.cursor()
#     sql = "INSERT INTO blog (title, content) VALUES (%s, %s)"
#     val = (title, content)
#     cur.execute(sql, val)
#     mysql.connection.commit()
#     cur.close()

#     return "Data Inserted Successfully!"

@app.route("/updatedata", methods=['POST'])
def update():
    json = request.get_json()
    id = json.get('id')  # You need the ID to know which record to update
    title = json.get('title')
    content = json.get('content')
    cur = mysql.connection.cursor()
    sql = "UPDATE blog SET title = %s, content = %s WHERE id = %s"
    val = [title, content, id]
    cur.execute(sql, val)
    mysql.connection.commit()
    cur.close()

    return "Data Updated Successfully!"

@app.route("/deletedata", methods=['POST'])
def delete():
    json = request.get_json()
    blog_id = json.get('id')  # ID of the post to delete
    
    cur = mysql.connection.cursor()
    sql = "DELETE FROM blog WHERE id = %s"
    val = (blog_id,)
    cur.execute(sql, val)
    mysql.connection.commit()
    cur.close()

    return "Data Deleted Successfully!"


@app.route("/getdata", methods=['GET'])
def get_data():
    cur = mysql.connection.cursor()
    sql = "SELECT id, title, content FROM blog"
    cur.execute(sql)
    rows = cur.fetchall()
    cur.close()

    # Convert rows (which is a tuple of tuples) to a list of dicts
    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "title": row[1],
            "content": row[2]
        })

    return jsonify(result)

if __name__ == "__main__":
    app.run()
