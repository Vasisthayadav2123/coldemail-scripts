import smtplib
import os
from recruiter_emails import recruiter_emails

#{"name":<recruiter_name>, "email":<recruiter_email>, "company":<company_name>}
#the items in the excel sheet should be in the following order

class coldmail:
    def __init__(self, recruiter_name, company_name, email_address):

        if (recruiter_name == None): recruiter_name = company_name + " hiring manager(s)"

        message = """
Hi {}!,

Hope you’re doing well! I’ll keep this short to respect your time — I’m Vasistha Yadav, really inspired by what you’re building at {} and would love the chance to intern with your team.

I’ve attached my resume for a quick look. Would be grateful for any opportunity to contribute and learn!

Thanks so much,
Vasistha Yadav
        """.format(recruiter_name, company_name)

        subject = "My interest in a SWE internship at {}".format(company_name)


        self.FROM = os.environ["gmail_email"]
        self.TO = [email_address]

        # Prepare message wrapper
        self.full_mail = """From: %s\r\nTo: %s\r\nSubject: %s\r\n\

        %s
        """ % (self.FROM, ", ".join(self.TO), subject, message)

        self.send_mail()

    def send_mail(self):
        # Send the mail
        server.sendmail(self.FROM, self.TO, self.full_mail)

if __name__ == "__main__":
    # run the script
    server = smtplib.SMTP("smtp.gmail.com:587")
    server.ehlo()
    server.starttls()
    server.login(os.environ["gmail_email"], os.environ["gmail_password"])

    for recruiter in recruiter_emails:
        coldmail(recruiter["name"], recruiter["company"], recruiter["email"])

    server.quit()

    print("All emails sent!")
