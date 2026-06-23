from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user import User
from app.schemas.user_schema import UserLoginRequest, UserSignupRequest


class AuthService:
    @staticmethod
    def signup(db: Session, payload: UserSignupRequest) -> User:
        existing = db.query(User).filter(User.email == payload.email).first()
        if existing:
            raise ValueError("Email already registered")

        user = User(
            full_name=payload.full_name,
            email=payload.email,
            password_hash=get_password_hash(payload.password),
            college_name=payload.college_name,
            branch=payload.branch,
            graduation_year=payload.graduation_year,
            target_company=payload.target_company,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def login(db: Session, payload: UserLoginRequest) -> tuple[User, str]:
        user = db.query(User).filter(User.email == payload.email).first()
        if not user or not verify_password(payload.password, user.password_hash):
            raise ValueError("Invalid email or password")

        token = create_access_token(data={"sub": str(user.id)})
        return user, token

    @staticmethod
    def get_profile(db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()
