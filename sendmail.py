import requests
import msal

def send_email_graph(subject, text_body, html_body):
    token = get_access_token()  # same msal function as above
    
    endpoint = f"https://graph.microsoft.com/v1.0/users/{EMAIL_ADDRESS}/sendMail"
    
    payload = {
        "message": {
            "subject": subject,
            "body": {"contentType": "HTML", "content": html_body},
            "toRecipients": [{"emailAddress": {"address": EMAIL_ADDRESS}}],
        }
    }
    
    response = requests.post(
        endpoint,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json=payload,
    )
    response.raise_for_status()