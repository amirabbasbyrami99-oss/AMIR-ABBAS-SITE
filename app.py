from flask import Flask, request
import time

app = Flask(__name__)

# تعداد تلاش‌ها و زمان قفل
attempts = 0
lock_time = 0

@app.route("/", methods=["GET", "POST"])
def home():
    global attempts, lock_time
    message = ""

    # بررسی قفل بودن
    if time.time() < lock_time:
        remaining = int(lock_time - time.time())
        message = f"⛔ شما باید {remaining} ثانیه صبر کنید!"
    else:
        if request.method == "POST":
            username = request.form["username"]
            password = request.form["password"]

            if username == "admin" and password == "1234":
                message = "🎉 تبریک میگم شما لاگین کردین!"
                attempts = 0
            else:
                attempts += 1
                if attempts >= 3:
                    lock_time = time.time() + 60  # قفل 1 دقیقه
                    attempts = 0
                    message = "⛔ سه بار اشتباه زدید! یک دقیقه صبر کنید."
                else:
                    message = "❌ رمز اشتباهه یکبار دیکه امتحان کن"

    return f"""
    <html>
    <head>
        <title>سایت امیرعباس</title>
    </head>
    <body style="text-align:center; font-family:Tahoma; background-color:#e6f2ff;">
        
        <h1>من امیر عباس 🖐 بایرامی هستم</h1>
        <h2>و دارم برنامه نویسی یاد میگیرم 😎</h2>

        <hr>
        <h3>فرم لاگین</h3>

        <form method="POST">
            <input type="text" name="username" placeholder="نام کاربری"><br><br>
            <input type="password" name="password" placeholder="رمز عبور"><br><br>
            <button type="submit">ورود</button>
        </form>

        <p style="color:red;">{message}</p>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
