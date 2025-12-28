from flask import Flask, render_template, request, redirect, url_for
import sqlite3, os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Upload folder create cheyyadam (okavela leka pothe)
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database connect helper
def get_db_connection():
    conn = sqlite3.connect('lost_found.db')   # ✅ same name as database.py
    conn.row_factory = sqlite3.Row
    return conn

# Home page
@app.route('/')
def home():
    return render_template('home.html')

# Report submit page
@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        name = request.form['name']
        item = request.form['item']
        description = request.form['description']
        contact = request.form['contact']

        photo = request.files['photo']
        photo_filename = None
        if photo and photo.filename != "":
            photo_filename = photo.filename
            photo.save(os.path.join(app.config['UPLOAD_FOLDER'], photo_filename))

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO reports (name, item, description, contact, photo) VALUES (?, ?, ?, ?, ?)",
            (name, item, description, contact, photo_filename)
        )
        conn.commit()
        conn.close()

        # ✅ Success redirect
        return redirect(url_for('view_reports', success=1))

    return render_template('report.html')

# View reports
@app.route('/view')
def view_reports():
    conn = get_db_connection()
    reports = conn.execute("SELECT * FROM reports").fetchall()
    conn.close()
    return render_template('view.html', reports=reports)

# Main run
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)








