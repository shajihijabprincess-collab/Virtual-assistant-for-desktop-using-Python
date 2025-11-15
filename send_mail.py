from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib

def send_email_gmail(sender_email, sender_password, receiver_email, subject, body):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()

        return "Email sent successfully!"
    except Exception as e:
        return f"Failed to send email: {str(e)}"
