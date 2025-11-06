import smtplib as smtplib




def send_notification(message):
    # message = message
    sender_email = " akanksha.cs22@bmsce.ac.in" # Replace with the Sender email
    password = "muqm oyaq pebj seik"
    receiver_email = " akankshasinga@gmail.com" # Replace with the Receiver email

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, message)
    print("mail sent")


