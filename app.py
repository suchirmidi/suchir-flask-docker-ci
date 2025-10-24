
from flask import Flask, render_template, request, redirect, url_for
import DAL

app = Flask(__name__)
DAL.init_db()

if not DAL.all_projects():
    DAL.add_project("EY Case — Helios AI Transformation",
                    "Consulting-style presentation outlining a hybrid AI strategy for a bank.",
                    "SuchirHeadshot.png")
    DAL.add_project("HR Employee Management System",
                    "Core CRUD + auth; packaged for quick review.",
                    "SuchirHeadshot.png")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    return render_template('projects.html', projects=DAL.all_projects())

@app.route('/contact', methods=['GET','POST'])
@app.route('/add', methods=['GET','POST'])
def project_form():
    if request.method == 'POST':
        title = request.form.get('title','').strip()
        desc = request.form.get('description','').strip()
        image = request.form.get('image','').strip()
        if title and desc and image:
            DAL.add_project(title, desc, image)
            return redirect(url_for('thanks'))
    return render_template('project_form.html')

@app.route('/thanks')
def thanks():
    return render_template('thanks.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
