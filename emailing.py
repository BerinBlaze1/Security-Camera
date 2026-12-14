############################################################################################################
# IMPORTS AND INPUTS
############################################################################################################


import smtplib
import imghdr
from email.message import EmailMessage


# Email inputs
password = 0# Enter email key here
sender = "0"# Enter email here in string form


############################################################################################################
# FUNCTIONS
############################################################################################################


def send_email(image_path):
    # Set up email message with security alert title
    email_message = EmailMessage()
    email_message["Subject"] = "Security Alert"
    email_message.set_content("Your security camera detected motion.")

    # Send a snapshot of the security image with the email
    with open(image_path, "rb") as image_file:
        content = image_file.read()
    email_message.add_attachment(content, maintype="image",
        subtype=imghdr.what(None, content))

    # setup and send email from gmail object
    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(sender, password)
    gmail.sendmail(sender, sender, email_message.as_string())
    gmail.quit()


############################################################################################################
# MAIN
############################################################################################################


if __name__ == '__main__':
    send_email("images/1.png")