from email.message import EmailMessage
import smtplib
import sys

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("No arguments provided.")
    else:
        emailAddress = sys.argv[1]
        subject = sys.argv[2]
        password = sys.argv[3]

        content = input("What is the content of the email: ")

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = emailAddress
        msg["To"] = emailAddress

        msg.set_content(content)

        with smtplib.SMTP_SSL(
                "smtp.gmail.com",
                465) as smtp:
            smtp.login(emailAddress, password)
            smtp.send_message(msg)

        print("Email sent.")