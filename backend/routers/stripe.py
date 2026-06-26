import stripe
from fastapi import APIRouter, Request, HTTPException, Depends
from core.config import settings
from database import db
from core.dependencies import get_current_user_id

router = APIRouter()
stripe.api_key = settings.STRIPE_SECRET_KEY

@router.post("/create-checkout-session")
async def create_checkout_session(user_id: str = Depends(get_current_user_id)):
    user = await db.fetchrow("SELECT email, stripe_customer_id FROM users WHERE id = $1", user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    try:
        # Create Stripe Checkout Session for the $50 subscription
        checkout_session = stripe.checkout.Session.create(
            customer_email=user["email"] if not user["stripe_customer_id"] else None,
            customer=user["stripe_customer_id"],
            payment_method_types=['card'],
            line_items=[{
                'price': settings.SUBSCRIPTION_PRICE_ID,
                'quantity': 1,
            }],
            mode='subscription',
            success_url='http://localhost:3000/app?session_id={CHECKOUT_SESSION_ID}',
            cancel_url='http://localhost:3000/pricing',
            metadata={"user_id": user_id}
        )
        return {"url": checkout_session.url}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhook")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.SignatureVerificationError as e:
        raise HTTPException(status_code=400, detail="Invalid signature")

    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        user_id = session.get("metadata", {}).get("user_id")
        stripe_customer_id = session.get("customer")
        
        if user_id and stripe_customer_id:
            await db.execute(
                "UPDATE users SET stripe_customer_id = $1, is_active = TRUE WHERE id = $2",
                stripe_customer_id, user_id
            )

    elif event['type'] == 'customer.subscription.deleted':
        subscription = event['data']['object']
        stripe_customer_id = subscription.get("customer")
        
        if stripe_customer_id:
            await db.execute(
                "UPDATE users SET is_active = FALSE WHERE stripe_customer_id = $1",
                stripe_customer_id
            )
            
    # Note: For the $40 fair-use limit, if they hit the limit, we'll mark is_active = FALSE from our backend logic,
    # and we can optionally cancel their Stripe subscription here or just block app usage and invoice them.
    
    return {"status": "success"}
