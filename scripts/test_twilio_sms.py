import argparse

from utils.send_message import send_twilio_message


def main() -> int:
    parser = argparse.ArgumentParser(description="Send a one-off Twilio test SMS.")
    parser.add_argument("recipient", help="Recipient phone number in E.164 format")
    args = parser.parse_args()

    sent = send_twilio_message(
        args.recipient,
        "Test SMS from the Volcano Monitoring Dashboard.",
    )
    if not sent:
        print("Test SMS failed. Check the credentials and Twilio logs.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())