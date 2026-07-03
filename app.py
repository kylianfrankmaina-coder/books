from flask import*
import pymysql
app=Flask(__name__) 

# define the route or end point
@app.route("/api/signup",methods=["POST"])
# define the function
def signup():
    name=request.form["name"]
    category=request.form["category"]
    author=request.form["author"]
    publisher=request.form["publisher"]
    publisher_year=request.form["publisher_year"]
    price=request.form["price"]
    stock_quantity=request.form["stock_quantity"]
    book_photo=request.form["book_photo"]

    # connection to database
    connection=pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="modcomfrancis",
    )

    # define the cursor
    cursor=connection.cursor()

    # define sql to insert users
    sql="insert into books(name,category,author,publisher,publisher_year,price,stock_quantity,book_photo)"
    # define your data
    # nb:coming from step 3
    data=(name,category,author,publisher,publisher_year,price,stock_quantity,book_photo)
    
    # execure/run query
    cursor.execute(sql.data)
    # commit/save changes
    connection.commit()
    return jsonify({"message:product added successfully"})

# define route/endpoint
@app.route("/api/signin",methods=["POST"])
# define the function
def signin():
    email=request.form["email"]
    password=request.form["password"]








# run the application
app.run(debug=True)

