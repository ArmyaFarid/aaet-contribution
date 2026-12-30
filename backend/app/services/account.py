from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from app import cruds
from app.core.security import get_password_hash, verify_password
from app.models import Account, Promotion, RoleEnum, School
from app.models.member import (
    UQ_MEMBER_EMAIL,
    UQ_MEMBER_PHONE,
    UQ_MEMBER_SCHOOL_MATRICULE,
)
from app.schemas.account import AccountSignup
from app.schemas.utils import Message

SIGNUP_CONFLICTS = {
    UQ_MEMBER_SCHOOL_MATRICULE: {
        "code": "matricule_taken",
        "message": "This matricule already exists in the selected school",
    },
    UQ_MEMBER_PHONE: {
        "code": "phone_taken",
        "message": "This phone number is already used",
    },
    UQ_MEMBER_EMAIL: {
        "code": "email_taken",
        "message": "This email is already used",
    },
}


class AccountService:
    def __init__(self, session: Session):
        self.session = session

    def signup(self, account_in: AccountSignup) -> Account:
        if not self.session.get(School, account_in.school_id):
            raise HTTPException(status_code=422, detail="Unknown school")
        if not self.session.get(Promotion, account_in.promotion_id):
            raise HTTPException(status_code=422, detail="Unknown promotion")

        role = cruds.get_role_by_name(session=self.session, name=RoleEnum.CONTRIBUTOR)
        if not role:
            raise RuntimeError("Role 'contributor' is missing: run scripts/prestart.sh")

        try:
            return cruds.create_account(
                session=self.session, account_in=account_in, role=role
            )
        except IntegrityError as exc:
            # The database decides, so concurrent sign-ups are covered too.
            self.session.rollback()
            diag = getattr(exc.orig, "diag", None)
            conflict = SIGNUP_CONFLICTS.get(
                getattr(diag, "constraint_name", None) or ""
            )
            if conflict is None:
                raise
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail=conflict
            ) from None

    def reset_password(self, account: Account, new_password: str) -> Message:
        verified, _ = verify_password(new_password, account.password_hash)
        if verified:
            raise HTTPException(
                status_code=422,
                detail="New password cannot be the same as the current one",
            )
        account.password_hash = get_password_hash(new_password)
        self.session.add(account)
        self.session.commit()
        return Message(message="Password updated successfully")
