from utils.twilio_config import get_twilio_credentials


def send_twilio_message(to_phone_number: str, message: str) -> bool:
    """
    Send an SMS message using Twilio.
    
    Args:
        to_phone_number (str): The recipient's phone number including country code
        message (str): The SMS message to send
        
    Returns:
        bool: True if the message was sent successfully, False otherwise
    """
    account_sid, auth_token, from_phone = get_twilio_credentials()
    if not all([account_sid, auth_token, from_phone]):
        print("Twilio credentials not configured. Cannot send SMS.")
        return False
    
    try:
        from twilio.rest import Client

        client = Client(account_sid, auth_token)

        sent_message = client.messages.create(
            body=message, from_=from_phone, to=to_phone_number
        )

        print(f"Message sent with SID: {sent_message.sid}")
        return True
    
    except Exception as e:
        print(f"Error sending SMS: {str(e)}")
        return False