from flask import Flask, render_template, request

app = Flask(__name__)

# Home route (use index.html as main page)
@app.route('/')
def home():
    return render_template('index.html')

# About page
@app.route('/about')
def about():
    return render_template('about.html')

# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/form')
def form():
    return render_template('form.html')


# Form submission route
@app.route('/submit', methods=['POST'])
def submit():
    # Get form data
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    gender = request.form.get('gender')
    country = request.form.get('country')
    subscribe = request.form.get('subscribe')

    # Print data in terminal
    print("Form Data Received:")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Password: {password}")
    print(f"Gender: {gender}")
    print(f"Country: {country}")
    print(f"Subscribed: {subscribe}")

    # Show success page
    return f"""
    <h2>Registration Successful!</h2>
    <p>Name: {name}</p>
    <p>Email: {email}</p>
    <a href="/">Go Back</a>
    """

if __name__ == '__main__':
    app.run(debug=True)