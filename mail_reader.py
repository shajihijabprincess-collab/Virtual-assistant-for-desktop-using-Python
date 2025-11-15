import os.path
import pickle
import pyttsx3
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file
            (r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\credentials.json.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    service = build('gmail', 'v1', credentials=creds)
    return service

def fetch_unread_emails(service, max_results=5):
    results = service.users().messages().list(userId='me', labelIds=['UNREAD'], maxResults=max_results).execute()
    return results.get('messages', [])

def get_email_details(service, msg_id):
    msg = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
    headers = msg['payload'].get('headers', [])
    sender = subject = ""
    for header in headers:
        if header['name'] == 'From':
            sender = header['value']
        elif header['name'] == 'Subject':
            subject = header['value']
    snippet = msg.get('snippet', '')
    return sender, subject, snippet

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

notified_mail_ids = set()

def notify_new_mails():
    try:
        service = get_gmail_service()
        messages = fetch_unread_emails(service)
        if not messages:
            return
        for msg in messages:
            if msg['id'] not in notified_mail_ids:
                sender, subject, snippet = get_email_details(service, msg['id'])
                notification = f"You got a new mail from {sender}. Subject: {subject}. Preview: {snippet}"
                try:
                    print(notification.encode('utf-8', errors='replace').decode('cp1252', errors='replace'))
                except Exception as e:
                    print(f"Error printing notification: {e}")
                speak(notification)
                notified_mail_ids.add(msg['id'])
    except Exception as e:
        print(f"Error in notify_new_mails: {e}")
           