import firebase_admin
from firebase_admin import credentials, messaging


# Initialize Firebase Admin SDK
# FIREBASE_CRED_PATH = "/var/www/html/School_Attendance_New/school_attendance/superuser/firebase-service-account.json"
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIREBASE_CRED_PATH = os.path.join(BASE_DIR, "superuser", "firebase-service-account.json")
# Initialize only once
if not firebase_admin._apps:
    cred = credentials.Certificate(FIREBASE_CRED_PATH)
    firebase_admin.initialize_app(cred)




def send_push_notification(token, title, body):
    """Sends a push notification with both notification and data payloads."""

    message = messaging.Message(
        notification=messaging.Notification(
            title=title,
            body=body
        ),
        data={  # 🔥 Include data payload for reliable delivery
            "title": title,
            "message": body  # Ensure this key matches your Android app's logic
        },
        token=token
    )

    try:
        response = messaging.send(message)
        print(f"Notification sent successfully: {response}")
        return response  # Firebase Message ID
    except Exception as e:
        print(f"Error sending notification: {str(e)}")
        return None

