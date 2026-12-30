import uuid

from sqlmodel import Session, select

from app.core.security import get_password_hash, verify_password
from app.models import Account, AccountRole, Member, Role
from app.schemas.account import AccountSignup

# Verified when no account matches, so both cases take a similar time.
DUMMY_HASH = get_password_hash("dummy-password")


def create_account(
    *, session: Session, account_in: AccountSignup, role: Role
) -> Account:
    """Create the member, its account and its role in a single commit."""
    assert role.id is not None
    member = Member(
        **account_in.model_dump(exclude={"password", "confirm_password"}),
    )
    account = Account(
        member_id=member.id, password_hash=get_password_hash(account_in.password)
    )
    account_role = AccountRole(account_id=account.id, role_id=role.id)
    session.add_all([member, account, account_role])
    session.commit()
    session.refresh(account)
    return account


def get_account_by_email(*, session: Session, email: str) -> Account | None:
    statement = select(Account).join(Member).where(Member.email == email)
    return session.exec(statement).first()


def authenticate(
    *, session: Session, school_id: uuid.UUID, matricule: str, password: str
) -> Account | None:
    statement = (
        select(Account)
        .join(Member)
        .where(Member.school_id == school_id, Member.matricule == matricule)
    )
    account = session.exec(statement).first()
    if not account:
        verify_password(password, DUMMY_HASH)
        return None

    verified, updated_password_hash = verify_password(password, account.password_hash)
    if not verified or not account.can_sign_in:
        return None
    if updated_password_hash:
        account.password_hash = updated_password_hash
        session.add(account)
        session.commit()
        session.refresh(account)
    return account
