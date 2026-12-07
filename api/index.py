from flask import Flask, render_template

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def home():
    # Portfolio Data
    portfolio_data = {
        "name": "TENTU GOWRI SUBRAHMANYA SRI RAM",
        "title": "Full Stack Developer | Software Engineer",
        "email": "t.gssriram8719@gmail.com",
        "mobile": "+91-8978668719",
        "portfolio": "https://tgssriram.tech",
        "linkedin": "https://www.linkedin.com/in/tgssriram",
        "github": "https://github.com/tgssriram8719",
        "about": "Final-year Computer Science student with hands-on experience in modern frontend technologies and a strong foundation in software engineering. Eager to apply clean code principles, agile methodologies, and problem-solving skills to build secure, scalable, end-to-end full stack applications.",
        "education_summary": "B.Tech CSE",
        "experience_summary": "3 Internships",
        "interests": "Full Stack Development, AI/ML",
        "education": [
            {
                "degree": "B.Tech - Computer Science and Engineering",
                "institution": "Dhanekula Institute of Engineering and Technology",
                "year": "Present",
                "score": "CGPA: 8.83",
                "courses": [
                    "Data Structures & Algorithms",
                    "Object-Oriented Programming",
                    "Database Management Systems",
                    "Machine Learning",
                    "Deep Learning"
                ]
            },
            {
                "degree": "Intermediate - MPC",
                "institution": "P.B Siddhartha College",
                "year": "2021-2023",
                "score": "Percentage: 83%"
            },
            {
                "degree": "Secondary Board - CBSE",
                "institution": "Dr.K.K.R Gowtham",
                "year": "2020-2021",
                "score": "Percentage: 70.2%"
            }
        ],
        
        "skills": {
            "languages": ["Java", "Python", "C", "SQL", "JavaScript"],
            "machine_learning": ["TensorFlow", "Google Earth Engine", "Google Gemini AI", "Data Preprocessing", "Model Training"],
            "frameworks": ["React.js", "Firebase", "Streamlit"],
            "tools": ["AWS", "Vercel", "Git", "Firestore", "Cloud Storage"],
            "concepts": ["Data Structures & Algorithms", "OOP", "Database Management Systems"],
            "soft_skills": ["Teamwork", "Time Management", "Communication", "Leadership"]
        },
        
        "experience": [
            {
                "title": "AI Machine Learning Engineer Intern",
                "company": "Blackbucks Education Pvt. Ltd.",
                "duration": "May 2026 - Jul 2026",
                "highlights": [
                    "Completed an 8-week AI Machine Learning Engineering internship under APSCHE guidelines, covering structured training sessions and practical assignments.",
                    "Participated in project-based learning focused on industry-relevant machine learning skills and professional competencies."
                ],
            },
            {
                "title": "Cyber Security Intern",
                "company": "Infosys Springboard",
                "duration": "Nov 2025 - Jan 2026",
                "highlights": [
                    "Developed a Cyber Risk Scoring and Threat Intelligence Aggregation Platform using Python to identify system vulnerabilities.",
                    "Built a scoring mechanism that evaluates vulnerabilities based on severity, exposure, and real-world exploitability."
                ],
            },
            {
                "title": "AWS Cloud Intern",
                "company": "Brain o Vision Solutions Pvt. Ltd",
                "duration": "Feb 2025 - Jun 2025",
                "highlights": [
                    "Worked on real-time AWS projects, gaining hands-on experience with cloud services and deployment pipelines.",
                    "Strengthened technical and problem-solving skills through professional project execution and industry practices."
                ],
            }
        ],
        
        "projects": [
            {
                "title": "Brain Tumor Detection",
                "description": "Built an AI-based MRI classification system using EfficientNetB0 to classify four brain tumor categories, achieving 90.3% test accuracy on 7,200 MRI images. Developed a full-stack application with authentication, prediction history, doctor remarks, and automated report generation.",
                "tech": ["Python", "TensorFlow", "EfficientNetB0", "FastAPI", "React"],
                "category": "Machine Learning",
            },
            {
                "title": "UniPeasy - AI-Powered Study Platform",
                "description": "Built and deployed a full-stack AI-powered study platform for engineering students. Integrated Google Gemini AI to power an AI Learning Assistant, Exam Strategist, and Skill Accelerator.",
                "tech": ["React.js", "Firebase", "Google Gemini AI", "Vercel"],
                "category": "Full-Stack Development",
                "image": "images/unipeasy.png",
                "link": "https://www.unipeasy.com/",
            },
            {
                "title": "Business Intelligence & Revenue Dashboard",
                "description": "Developed a responsive revenue dashboard to monitor business revenue, client metrics, and industry-wise performance. Integrated Google Sheets for data collection and visualization, and used n8n to automate workflows and streamline data processing between connected services.",
                "tech": ["React", "TypeScript", "n8n", "Google Sheets", "Recharts", "Tailwind CSS"],
                "category": "Business Intelligence",
                "image": "images/revenue-dashboard.png",
                "link": "https://github.com/tgssriram8719/revenue-dashboard",
            },
        ],
        
        "certifications": [
            {"name": "Microsoft Certified: SQL AI Developer Associate", "issuer": "Microsoft", "date": "Jul 2026"},
            {"name": "Introduction to Artificial Intelligence", "issuer": "Google", "date": "May 2025"},
            {"name": "Database Management System", "issuer": "Infosys Springboard", "date": "Jan 2025"},
            {"name": "Python Foundation", "issuer": "Infosys Spring Board", "date": "Sep 2024"},
            {"name": "JAVA", "issuer": "Udemy", "date": "Jul 2024"}
        ],
    }
    
    return render_template('index.html', data=portfolio_data)

if __name__ == '__main__':
    app.run(debug=True)
