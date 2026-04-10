from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'super_secret_premium_key'

# In-memory dictionary for profile data
PROFILE_DATA = {
    "name": "Divyanshu Tarudkar",
    "title": "Fullstack Developer",
    "dob": "01/06/2005",
    "father_name": "Manoj Tarudkar",
    "email": "setutarudkar@gmail.com",
    "phone": "+91 7566991075",
    "about": "Passionate Fullstack Developer eager to build scalable web applications and explore new technologies. Currently pursuing my B.Tech in CSE with strong foundational skills in Python and modern JavaScript frameworks.",
    "profile_picture": "images/profile.png",
    "education": [
        {"degree": "B.Tech in Computer Science and Engineering", "year": "2024 - 2028"},
        {"degree": "12th Standard", "year": "2022"},
        {"degree": "10th Standard", "year": "2020"}
    ],
    "skills": [
        {"name": "Python", "proficiency": 85},
        {"name": "React", "proficiency": 75},
        {"name": "JavaScript", "proficiency": 80},
        {"name": "HTML & CSS", "proficiency": 90}
    ],
    "projects": [
        {
            "title": "Digital Profile",
            "description": "A responsive personal portfolio website built with HTML, CSS, and Flask to showcase my skills and projects.",
            "url": "#",
            "repo": "#"
        },
        {
            "title": "AI Chat Bot",
            "description": "An interactive chatbot utilizing natural language processing to assist users with general queries and tasks.",
            "url": "#",
            "repo": "#"
        },
        {
            "title": "AI Personal Assistant",
            "description": "A sophisticated AI assistant capable of voice recognition, task automation, and providing personalized insights.",
            "url": "#",
            "repo": "#"
        }
    ],
    "socials": [
        {"platform": "GitHub", "url": "https://github.com/divyanshutarudkar-lab", "icon": "fab fa-github"},
        {"platform": "LinkedIn", "url": "https://linkedin.com/in/divyanshu", "icon": "fab fa-linkedin-in"}
    ]
}

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', profile=PROFILE_DATA)

@app.route('/contact', methods=['POST'])
def contact():
    # Example logic for a contact form submission
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    # In a real app, you would send an email or save to DB here.
    # For now, we'll just flash a success message.
    print(f"Received message from {name} ({email}): {message}")
    flash("Thank you! Your message has been sent successfully.")
    
    return redirect(url_for('index', _anchor='contact'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
