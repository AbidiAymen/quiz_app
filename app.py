#app.py
# To run this, you'll first need to install Flask:
# pip install Flask

from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

@app.route("/")
def landing_page():
    """Renders the main landing page."""
    return render_template('landing.html')

@app.route("/create")
def create_quiz():
    """Renders the quiz creation form page."""
    return render_template('create.html')

@app.route("/load")
def load_quiz():
    """Renders the page to load a quiz from a file."""
    return render_template('load.html')

@app.route("/game")
def quiz_game():
    """Renders the main game page. The data will be loaded by JavaScript in the browser."""
    return render_template('game.html')

@app.route("/gm_view")
def gm_view():
    """Renders the Game Master's answer sheet view."""
    return render_template('gm_view.html')

if __name__ == "__main__":
    app.run(debug=True)


