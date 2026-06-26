import uuid
from typing import Optional
from database import db
from core.config import settings
from services.email_service import send_limit_exceeded_email

async def track_api_cost(user_id: str, session_id: Optional[str], service_name: str, cost: float):
    # Log the specific cost
    await db.execute(
        "INSERT INTO api_usage_logs (user_id, session_id, service_name, cost) VALUES ($1, $2, $3, $4)",
        user_id, session_id, service_name, cost
    )
    
    # Update running total and fetch it
    new_total = await db.fetchval(
        "UPDATE users SET total_usage_cost = total_usage_cost + $1 WHERE id = $2 RETURNING total_usage_cost",
        cost, user_id
    )
    
    # Check if they crossed the $40 limit
    if new_total > settings.MAX_MONTHLY_COST_LIMIT:
        user_email = await db.fetchval("SELECT email FROM users WHERE id = $1", user_id)
        
        # Block user
        await db.execute("UPDATE users SET is_active = FALSE WHERE id = $1", user_id)
        
        # Send email (Unpaid invoice/Limit reached)
        await send_limit_exceeded_email(user_email)
        
        # Optionally, we could create an immediate Stripe invoice here
        
    return new_total
