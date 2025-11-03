import enum
from application.database import db

class TokenType(enum.Enum):
    ACCESS = 'access'
    REFRESH = 'refresh'
    VERIFICATION = 'verification'
    PASSWORD_RESET = 'password_reset'

class Token(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    token_type = db.Column(db.Enum(TokenType), nullable=False)
    token = db.Column(db.String(256), unique=True, nullable=False)
    user_agent = db.Column(db.String(256))
    ip_address = db.Column(db.String(45))
    revoked = db.Column(db.Boolean, default=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), server_onupdate=db.func.now())