from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API Settings
    PROJECT_NAME: str = "DocSay API"
    VERSION: str = "0.1.0"
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/docsay"
    
    # Security (JWT)
    SECRET_KEY: str = "super-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 # 7 days for MVP convenience

    # Stripe
    STRIPE_SECRET_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""
    SUBSCRIPTION_PRICE_ID: str = ""
    
    # Azure OpenAI
    AZURE_OPENAI_API_KEY: str = ""
    AZURE_OPENAI_ENDPOINT: str = ""
    AZURE_OPENAI_DEPLOYMENT_NAME: str = "gpt-4o-mini"
    
    # Cost Limit
    MAX_MONTHLY_COST_LIMIT: float = 40.00

    class Config:
        env_file = ".env"

settings = Settings()
