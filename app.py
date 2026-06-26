from flask import Flask, render_template, request, redirect, flash, url_for
import smtplib
from email.message import EmailMessage
import os

app = Flask(__name__)
app.secret_key = "nimesh_secret_key_2024"

# Gmail credentials
EMAIL_ADDRESS = "khushalnariya912@gmail.com"
# Replace with your actual 16-char app password (remove spaces)
EMAIL_PASSWORD = "pbpyatkuovrquqpz"


@app.route('/', methods=['GET', 'POST'])
def send_email():
    if request.method == 'POST':
        receiver = request.form.get('email')

        if not receiver:
            flash("❌ Please enter a valid email address!", "danger")
            return redirect(url_for('send_email'))

        # Create email message
        msg = EmailMessage()
        msg['Subject'] = "Application for Full Stack Developer"
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = receiver

        # Add headers to bypass Avast signature
        msg['X-Mailer'] = 'Python-Flask-SMTP'
        msg['X-Priority'] = '3'

        # Email body (plain text version)
        email_body = """Dear Hiring Manager / HR Team,

I am writing to express my interest in Full Stack Developer / Backend Developer opportunities at your organization. I am a Bachelor of Computer Application (BCA) graduate with hands-on experience in building scalable web applications using Python (Django/DRF) and React.js.

I have focused on building end-to-end applications that solve real-world problems. Below are two of my featured projects:

1. E-Waste Recycling & Drop Point Platform
   - Tech Stack: React.js, Django REST Framework (DRF), MySQL, Leaflet.js, Bootstrap
   - Details: Developed a platform to digitize e-waste recycling and reward redemption. Integrated Leaflet.js APIs for dynamic drop-point locator maps with custom routing, engineered a backend rules engine to dynamically calculate reward points, and designed a secure checkout wizard with wallet balance validation.
   - GitHub: https://github.com/khushalNariya

2. Car Parking Management System
   - Tech Stack: React.js, Django REST Framework, MySQL, Bootstrap
   - Details: Built a full-stack admin panel. Implemented JWT-based authentication and role-based access control (RBAC), and integrated REST APIs using Axios to support real-time CRUD operations for parking slots.

My technical toolkit includes:
- Languages: Python, JavaScript, SQL, PHP, HTML5, CSS3
- Frameworks & Libraries: Django, React.js, Django REST Framework (DRF), Celery, WebSockets
- Tools & Databases: Git, GitHub, MySQL, PostgreSQL, Postman, Redis

I have attached my resume for your consideration. I am available for an immediate start and am highly open to remote (Work From Home) opportunities.

GitHub Profile: https://github.com/khushalNariya
LinkedIn Profile: https://www.linkedin.com/in/khushal-nariya

Thank you for your time and consideration.

Best regards,
Khushal Nariya
Phone: +91 9773179594
Email: khushalnariya912@gmail.com
Rajkot, Gujarat
"""
        msg.set_content(email_body)

        # Add HTML version for better formatting
        html_body = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f8fafc; color: #334155; -webkit-font-smoothing: antialiased;">
    <table border="0" cellpadding="0" cellspacing="0" width="100%" style="background-color: #f8fafc; padding: 20px 0;">
        <tr>
            <td align="center">
                <!-- Card Container -->
                <table border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 600px; background-color: #ffffff; border-radius: 12px; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05); overflow: hidden; border: 1px solid #e2e8f0;">
                    
                    <!-- Header Banner -->
                    <tr>
                        <td style="background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 32px 24px; text-align: center; border-bottom: 3px solid #2563eb;">
                            <h1 style="margin: 0; font-size: 24px; color: #ffffff; font-weight: 700; letter-spacing: -0.5px;">Khushal Nariya</h1>
                            <p style="margin: 6px 0 0 0; font-size: 15px; color: #94a3b8; font-weight: 500;">Full Stack Developer (Python/Django &amp; React.js)</p>
                        </td>
                    </tr>
                    
                    <!-- Email Content Area -->
                    <tr>
                        <td style="padding: 32px 28px;">
                            <p style="margin-top: 0; margin-bottom: 16px; font-size: 16px; line-height: 1.6; color: #334155;">Dear Hiring Manager / HR Team,</p>
                            
                            <p style="margin-bottom: 24px; font-size: 15px; line-height: 1.6; color: #334155;">
                                I am writing to express my interest in Full Stack or Backend Developer opportunities at your organization. I am a Bachelor of Computer Application (BCA) graduate with hands-on experience in building scalable web applications. Over the past year, I have focused on building robust backends with <strong>Django REST Framework (DRF)</strong> and dynamic frontends with <strong>React.js</strong>.
                            </p>
                            
                            <!-- Section Title -->
                            <h2 style="margin-top: 0; margin-bottom: 16px; font-size: 16px; font-weight: 700; color: #0f172a; text-transform: uppercase; letter-spacing: 0.5px; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px;">Featured Projects</h2>
                            
                            <!-- Project 1: E-Waste -->
                            <div style="margin-bottom: 24px; background-color: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0; padding: 16px;">
                                <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                    <tr>
                                        <td>
                                            <h3 style="margin: 0 0 4px 0; font-size: 16px; font-weight: 700; color: #0f172a;">
                                                E-Waste Recycling &amp; Drop Point Platform
                                            </h3>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="padding-bottom: 8px;">
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px; margin-right: 4px;">React.js</span>
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px; margin-right: 4px;">Django DRF</span>
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px; margin-right: 4px;">Leaflet.js</span>
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px;">MySQL</span>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="font-size: 13.5px; line-height: 1.5; color: #475569;">
                                            • Built a complete web app with <strong>React.js</strong> and <strong>Django REST Framework</strong> to digitize e-waste drop-offs and reward redemption.<br>
                                            • Integrated <strong>Leaflet.js</strong> maps to calculate and plot routes to the nearest recycling centers.<br>
                                            • Developed a backend point-calculation rules engine and dynamic wallet balance system secured with JWT.
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="padding-top: 10px;">
                                            <a href="https://github.com/khushalNariya" style="font-size: 13px; color: #2563eb; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center;">View Project Code &rarr;</a>
                                        </td>
                                    </tr>
                                </table>
                            </div>
                            
                            <!-- Project 2: Car Parking -->
                            <div style="margin-bottom: 28px; background-color: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0; padding: 16px;">
                                <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                    <tr>
                                        <td>
                                            <h3 style="margin: 0 0 4px 0; font-size: 16px; font-weight: 700; color: #0f172a;">
                                                Car Parking Management System
                                            </h3>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="padding-bottom: 8px;">
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px; margin-right: 4px;">React.js</span>
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px; margin-right: 4px;">Django DRF</span>
                                            <span style="display: inline-block; background-color: #dbeafe; color: #1e40af; font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 4px;">MySQL</span>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="font-size: 13.5px; line-height: 1.5; color: #475569;">
                                            • Engineered a comprehensive parking dashboard with slot assignment mechanisms and JWT-based authentication.<br>
                                            • Designed Role-Based Access Control (RBAC) separating administrative actions from client requests.<br>
                                            • Utilized Axios-based asynchronous APIs for real-time CRUD operations.
                                        </td>
                                    </tr>
                                    <tr>
                                        <td style="padding-top: 10px;">
                                            <a href="https://github.com/khushalNariya" style="font-size: 13px; color: #2563eb; font-weight: 600; text-decoration: none;">View Project Code &rarr;</a>
                                        </td>
                                    </tr>
                                </table>
                            </div>
                            
                            <!-- Section Title: Skills -->
                            <h2 style="margin-top: 0; margin-bottom: 16px; font-size: 16px; font-weight: 700; color: #0f172a; text-transform: uppercase; letter-spacing: 0.5px; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px;">Technical Toolkit</h2>
                            
                            <table border="0" cellpadding="0" cellspacing="0" width="100%" style="margin-bottom: 28px;">
                                <tr>
                                    <td width="30%" valign="top" style="font-size: 13.5px; font-weight: bold; color: #0f172a; padding: 4px 0;">Languages:</td>
                                    <td width="70%" style="font-size: 13.5px; color: #475569; padding: 4px 0;">Python, JavaScript (ES6+), SQL, PHP, HTML5, CSS3</td>
                                </tr>
                                <tr>
                                    <td valign="top" style="font-size: 13.5px; font-weight: bold; color: #0f172a; padding: 4px 0;">Backend:</td>
                                    <td style="font-size: 13.5px; color: #475569; padding: 4px 0;">Django, Django REST Framework (DRF), Celery, WebSockets</td>
                                </tr>
                                <tr>
                                    <td valign="top" style="font-size: 13.5px; font-weight: bold; color: #0f172a; padding: 4px 0;">Frontend:</td>
                                    <td style="font-size: 13.5px; color: #475569; padding: 4px 0;">React.js, Tailwind CSS, Bootstrap, jQuery, AJAX</td>
                                </tr>
                                <tr>
                                    <td valign="top" style="font-size: 13.5px; font-weight: bold; color: #0f172a; padding: 4px 0;">Databases/Tools:</td>
                                    <td style="font-size: 13.5px; color: #475569; padding: 4px 0;">MySQL, PostgreSQL, Redis, Git, GitHub, Postman, VS Code</td>
                                </tr>
                            </table>
                            
                            <!-- Call to Action -->
                            <table border="0" cellpadding="0" cellspacing="0" width="100%" style="margin-top: 10px; margin-bottom: 30px;">
                                <tr>
                                    <td align="center">
                                        <a href="https://github.com/khushalNariya" style="background-color: #2563eb; color: #ffffff; text-decoration: none; font-size: 15px; font-weight: 600; padding: 12px 28px; border-radius: 6px; display: inline-block; box-shadow: 0 4px 6px rgba(37, 99, 235, 0.15);">Explore My GitHub Portfolio</a>
                                    </td>
                                </tr>
                            </table>
                            
                            <p style="margin-bottom: 0; font-size: 15px; line-height: 1.6; color: #334155;">
                                I have attached my resume and am available for immediate technical rounds and discussions. I look forward to hearing how my background and hands-on projects align with your engineering needs.
                            </p>
                        </td>
                    </tr>
                    
                    <!-- Footer -->
                    <tr>
                        <td style="background-color: #f1f5f9; padding: 24px 28px; border-top: 1px solid #e2e8f0; text-align: left; font-size: 13px; line-height: 1.5; color: #64748b;">
                            <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                <tr>
                                    <td width="60%">
                                        <strong>Khushal Nariya</strong><br>
                                        Rajkot, Gujarat, India<br>
                                        Mobile: +91 9773179594
                                    </td>
                                    <td width="40%" align="right" valign="bottom">
                                        Email: <a href="mailto:khushalnariya912@gmail.com" style="color: #2563eb; text-decoration: none;">khushalnariya912@gmail.com</a><br>
                                        GitHub: <a href="https://github.com/khushalNariya" style="color: #2563eb; text-decoration: none;">khushalNariya</a>
                                    </td>
                                </tr>
                            </table>
                        </td>
                    </tr>
                </table>
            </td>
        </tr>
    </table>
</body>
</html>
"""
        msg.add_alternative(html_body, subtype='html')

        # Attach resume
        resume_path = "static/Khushal__Nariya.pdf"

        try:
            if os.path.exists(resume_path):
                with open(resume_path, "rb") as f:
                    file_data = f.read()
                    msg.add_attachment(file_data, maintype='application',
                                       subtype='pdf', filename="Khushal_Nariya_Resume.pdf")
            else:
                flash(
                    "⚠️ Warning: Resume file not found. Email sent without attachment.", "warning")
        except Exception as e:
            flash(f"⚠️ Warning: Could not attach resume: {str(e)}", "warning")

        # Send email
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)
            flash(f"✅ Email sent successfully to {receiver}!", "success")
        except smtplib.SMTPAuthenticationError:
            flash(
                "❌ Authentication failed! Please check your email and app password.", "danger")
        except Exception as e:
            flash(f"❌ Error sending email: {str(e)}", "danger")

        return redirect(url_for('send_email'))

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
