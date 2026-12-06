from emails import email_body, email_recipient, email_sender, email_subject


print(f'Sender email address: {email_sender()}')
print(f'Recipient email address: {email_recipient()}')
print(f'Email subject: {email_subject()}')
print('Email body:')
print(email_body())