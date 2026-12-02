import os


def get_twilio_credentials() -> tuple[str | None, str | None, str | None]:
    """Read Twilio credentials from environment variables or Streamlit secrets."""
    names = (
        "TWILIO_ACCOUNT_SID",
        "TWILIO_AUTH_TOKEN",
        "TWILIO_PHONE_NUMBER",
    )
    credentials = [os.environ.get(name) for name in names]

    if all(credentials):
        return tuple(credentials)

    try:
        import streamlit as st

        secrets = st.secrets
        twilio_secrets = secrets.get("twilio", {})
    except Exception:
        secrets = {}
        twilio_secrets = {}

    return tuple(
        value or twilio_secrets.get(name) or secrets.get(name)
        for name, value in zip(names, credentials)
    )