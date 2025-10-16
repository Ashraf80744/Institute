from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    courses = [
        "Terraform",
        "Shell Scripting",
        "Linux",
        "MicroSoft Azure Cloud"
        "Python",
        "Realtime Projects",
        "AWS Cloud Servies",
        "DevOps CI/CD Jenkins",
        "Java Full Stack Development",
        "Generative AI",
        "Web Development(HTML, CSS, JavaScript, React JS)"
    ]
    skills = [
        "Data Science",
        "Machine Lrarning",
        "Artificial Intelligence",
        "Business Analysis",
        "Data Analysis",
        "MicroSoft BI"
        "SQL"
    ]
    testing_tools = [
        "Automation Testing",
        "Selenium",
        "Automation Frameworks & Test Manageent Tools"
    ]
    features = [
        "Realtime Live Projects",
        "Daily Tasks",
        "Errors & Trouble Shooting",
        "Resume Building",
        "Interview Coaching Tips"
    ]
    return render_template("index.html", courses =courses, skills=skills, testing_tools=testing_tools, features=features)
if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=9090)
