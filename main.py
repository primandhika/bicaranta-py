from flask import Flask, render_template, abort
from app.data import get_materials

app = Flask(__name__)

@app.route('/')
def index():
    all_levels_data = get_materials()
    # The 'levels' variable passed to the template now contains the full dictionary
    # for each level, including 'title', 'description', and 'icon_class'.
    return render_template('index.html', levels=all_levels_data)

@app.route('/materi/<level_name>')
def materi(level_name):
    all_materials = get_materials()
    level_data = all_materials.get(level_name)

    if not level_data:
        abort(404) # If the level doesn't exist, show a 404 page

    return render_template('materi.html', level=level_data, level_name=level_name)

if __name__ == '__main__':
    app.run(debug=True)
