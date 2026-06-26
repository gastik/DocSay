import logging

logger = logging.getLogger(__name__)

async def send_limit_exceeded_email(to_email: str):
    # MVP: Mock email sending. In production, use SendGrid or Azure Communication Services
    logger.warning(f"MOCK EMAIL TO {to_email}: Subject: Action Required - DocSay Fair Use Limit Reached ($40). Please settle your unpaid invoice.")

async def send_password_reset_email(to_email: str, token: str):
    reset_link = f"http://localhost:3000/reset-password?token={token}"
    logger.warning(f"MOCK EMAIL TO {to_email}: Subject: Password Reset Request. Link: {reset_link}")

async def send_password_changed_email(to_email: str):
    logger.warning(f"MOCK EMAIL TO {to_email}: Subject: Your DocSay password was recently changed.")
