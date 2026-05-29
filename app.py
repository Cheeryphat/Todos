from flask import Flask,render_template,request,redirect,session
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
users ={}
todos={}
app.secret_key = "Cheeryphat"
@app.route("/")
def home():
   return render_template("login.html")


@app.route("/register",methods=["POST", "GET"])
def register():
    if request.method =="POST":
        firstname = request.form.get("firstname")
        lastname = request.form.get("lastname")
        username = request.form.get("username")
        password = request.form.get("password")
        if username in users:
            return "Username already exist"
        hashed_password = generate_password_hash(password)
        users[username] = {
            "firstname": firstname,
            "lastname" : lastname,
            "password": hashed_password

        }
        todos["username"] =[]
        return redirect("/")
        
    return render_template("register.html")

@app.route("/login", methods=["POST"])
def login():
    username =request.form.get("username")
    password = request.form.get("password")
    if username in users:
        user = users[username]
        if check_password_hash(user["password"],password):
            session["username"] =username
            return redirect ("/dashboard")
        else:
            return redirect("/")
    else :
        return redirect("/")
    

@app.route("/dashboard")
def dashoard():
    if "username" not in session:
        return redirect("/")
    else:
        username = session["username"]
        loggedin_user = users[username]
        
    return render_template("dashboard.html", my_userFirstname = loggedin_user["firstname"],todos=todos)

@app.route("/add-todo", methods=["POST"])
def add_todo():
    if "username" not in session:
        return redirect("/")
    else:
        username = session["username"]
        task = request.form.get("todo")
        todos[username].append(task)

    return render_template("dashboard.html")
@app.route("/delete-todo", methods=["POST"])
def delete_todo():
    if "username" not in session:
        return redirect("/")
    else:
       username = session["username"]
       task = request.form.get("todo")
       todos[username].remove(task)

# @app.route("/display-users")
# def display_users():
#     return render_template("display-users.html", users=users)

app.run(debug = True)