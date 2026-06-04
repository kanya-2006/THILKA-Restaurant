from flask import Flask ,render_template,request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("homepage.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/food/<item>")
def food_detail(item):

    foods = {

        "biryani": {
            "name": "Chicken Biryani",
            "price": "250",
            "image": "/static/Image/briyani.jpg",
            "description": "Traditional chicken biryani."
        },

        "pizza": {
            "name": "Pizza",
            "price": "299",
            "image": "/static/Image/pizza.jpg",
            "description": "Cheesy pizza."
        },

        "burger": {
            "name": "Burger",
            "price": "199",
            "image": "/static/Image/burger.jpg",
            "description": "Juicy burger."
        },

        "friedrice": {
            "name": "Fried Rice",
            "price": "220",
            "image": "/static/Image/friedrice.jpg",
            "description": "Delicious fried rice."
        },

        "noodles": {
            "name": "Noodles",
            "price": "180",
            "image": "/static/Image/noodles.jpg",
            "description": "Hot noodles."
        },

        "chicken65": {
            "name": "Chicken 65",
            "price": "200",
            "image": "/static/Image/chicken65.jpg",
            "description": "Spicy chicken 65."
        },

        "salad": {
            "name": "Salad",
            "price": "150",
            "image": "/static/Image/salad.jpg",
            "description": "Healthy salad."
        },

        "juice": {
            "name": "Fresh Juice",
            "price": "120",
            "image": "/static/Image/juice.jpg",
            "description": "Natural fruit juice."
        },

        "cake": {
            "name": "Chocolate Cake",
            "price": "160",
            "image": "/static/Image/cake.jpg",
            "description": "Chocolate cake."
        },

        "icecream": {
            "name": "Ice Cream",
            "price": "100",
            "image": "/static/Image/icecream.jpg",
            "description": "Creamy ice cream."
        }
    }

    food = foods.get(item)

    return render_template(
        "food_detail.html",
        food_name=food["name"],
        price=food["price"],
        image=food["image"],
        description=food["description"]
    )

import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kanya@22",
    database="thilka_restaurant"
)

cursor = db.cursor()

@app.route("/reservation", methods=["GET", "POST"])
def reservation():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        booking_date = request.form["booking_date"]
        booking_time = request.form["booking_time"]
        guests = request.form["guests"]
        special_request = request.form["special_request"]

        sql = """
        INSERT INTO reservations
        (full_name, email, phone, booking_date, booking_time, guests, special_request)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            full_name,
            email,
            phone,
            booking_date,
            booking_time,
            guests,
            special_request
        )

        cursor.execute(sql, values)
        db.commit()

        return f"""
        <!DOCTYPE html>
        <html>
        <head>
        <title>Reservation Confirmed</title>

        <style>
        body{{
            margin:0;
            font-family:Poppins,sans-serif;
            background:linear-gradient(135deg,#0d47a1,#42a5f5);
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }}

        .card{{
            background:white;
            width:550px;
            padding:40px;
            border-radius:20px;
            text-align:center;
            box-shadow:0 15px 35px rgba(0,0,0,0.2);
        }}

        h1{{
            color:#0d47a1;
        }}

        .details{{
            text-align:left;
            margin-top:25px;
            font-size:18px;
            line-height:2;
        }}

        .btn{{
            display:inline-block;
            margin-top:20px;
            padding:12px 25px;
            background:#1565c0;
            color:white;
            text-decoration:none;
            border-radius:30px;
        }}
        </style>

        </head>

        <body>

        <div class="card">

        <h1>🎉 Reservation Confirmed 🎉</h1>
        <p>🍽️ Thank you for choosing THILKA Restaurant</p>

        <div class="details">
        📅 <b>Date:</b> {booking_date}<br>
        ⏰ <b>Time:</b> {booking_time}<br>
        👥 <b>Guests:</b> {guests}<br>
        📞 <b>Phone:</b> {phone}<br>
        👤 <b>Name:</b> {full_name}
        </div>

        <p style="margin-top:20px;">
        👨‍🍳 Our team is ready to serve you.<br>
        💙 Have a wonderful dining experience!
        </p>

        <a href="/" class="btn">🏠 Back To Home</a>

        </div>

        </body>
        </html>
        """

    return render_template("reservation.html")

if __name__ == "__main__":
    app.run(debug=True)































