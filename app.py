from flask import Flask,render_template,request,redirect
import sqlite3
app=Flask(__name__)
def create_table():
    conn = sqlite3.connect("foodbridge.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donations(
            id INTEGER PRIMARY KEY 
    AUTOINCREMENT,
            donor TEXT,
            food TEXT,
            quantity INTEGER,
            location TEXT
        )
    """)
    conn.commit()
    conn.close()
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/available")
def available():
    conn=sqlite3.connect("foodbridge.db")
    cursor=conn.cursor()
    search = (request.args.get("search") or request.args.get("Search") or request.args.get("location") or "").strip()
    if search:
        pattern="%" + search + "%"
        cursor.execute("SELECT * FROM donations where LOWER(food) LIKE LOWER(?) OR LOWER(location) LIKE LOWER(?)",(pattern, pattern),)
    else:
        cursor.execute("SELECT * FROM donations")
    donations=cursor.fetchall()
    conn.close()
    return render_template("available.html",donations=donations)
@app.route("/donate", methods=["POST"])
def donate():
    donor = request.form["donor"]
    food = request.form["food"]
    quantity=request.form["quantity"]
    location=request.form["location"]
    if not donor.strip() or not food.strip() or not location.strip() or not quantity.strip():
        return "Please fill all fields!"
    if not quantity.isdigit() or int(quantity) <= 0:
        return "Please enter a valid quantity!"
    conn = sqlite3.connect("foodbridge.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO donations (donor,food,quantity,location)
        VALUES(?,?,?,?)""",
        (donor,food,quantity,location))
    conn.commit()
    conn.close()
    return f"THANK YOU {donor}! Your location has been saved successfully."
@app.route("/delete/<int:id>")
def delete_donation(id):
    conn = sqlite3.connect("foodbridge.db")
    cursor=conn.cursor()
    conn.execute("DELETE FROM donations WHERE ID = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/available")
if __name__ == "__main__":
    create_table()
    app.run(debug=True)

