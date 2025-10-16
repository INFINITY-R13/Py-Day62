# main.py
from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired, URL
import csv

# --- App and Form Setup ---

# Initialize the Flask application
app = Flask(__name__)
# Set a secret key for CSRF protection in forms
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
# Initialize Bootstrap for styling
Bootstrap5(app)


# Define the form for adding a new cafe using Flask-WTF
class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired()])
    location = StringField("Cafe Location on Google Maps (URL)", validators=[DataRequired(), URL()])
    open = StringField("Opening Time e.g. 8AM", validators=[DataRequired()])
    close = StringField("Closing Time e.g. 5:30PM", validators=[DataRequired()])
    coffee_rating = SelectField("Coffee Rating", choices=["1star", "2stars", "3stars", "4stars", "5stars"], validators=[DataRequired()])
    wifi_rating = SelectField("Wifi Strength Rating", choices=["none", "1star", "2stars", "3stars", "4stars", "5stars"], validators=[DataRequired()])
    power_rating = SelectField("Power Socket Availability", choices=["none", "1star", "2stars", "3stars", "4stars", "5stars"], validators=[DataRequired()])
    submit = SubmitField('Submit')


# --- Route Definitions ---

# Route for the home page
@app.route("/")
def home():
    # Renders the main index page
    return render_template("index.html")


# Route for adding a new cafe
@app.route('/add', methods=["GET", "POST"])
def add_cafe():
    form = CafeForm()
    # This block executes when the user submits the form
    if form.validate_on_submit():
        # Create a list of the new cafe data from the form
        new_data = [
            form.cafe.data,
            form.location.data,
            form.open.data,
            form.close.data,
            form.coffee_rating.data,
            form.wifi_rating.data,
            form.power_rating.data
        ]
        # **FIXED**: Use the csv module to append the new row.
        # This correctly handles commas and newlines.
        with open("cafe-data.csv", mode="a", encoding='utf-8', newline='') as csv_file:
            writer = csv.writer(csv_file, delimiter='\t')
            writer.writerow(new_data)
        # Redirect to the page that shows all cafes
        return redirect(url_for('cafes'))
    # This renders the form page for a GET request
    return render_template('add.html', form=form)


# Route for displaying all cafes
@app.route('/cafes')
def cafes():
    # Open the CSV file to read the data
    with open('cafe-data.csv', newline='', encoding='utf-8') as csv_file:
        csv_data = csv.reader(csv_file, delimiter='\t')
        list_of_rows = []
        for row in csv_data:
            list_of_rows.append(row)
    # Renders the page, passing the cafe data to the template
    return render_template('cafes.html', cafes=list_of_rows)


# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=5002)