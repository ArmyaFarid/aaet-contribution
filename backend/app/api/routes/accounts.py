from typing import Any

from fastapi import APIRouter

from app.api.deps import CurrentAccount, SessionDep
from app.schemas.account import AccountPublic, AccountSignup
from app.services.account import AccountService

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("/signup", response_model=AccountPublic, status_code=201)
def signup(session: SessionDep, account_in: AccountSignup) -> Any:
    """Create a member and its account. The role is always contributor."""
    return AccountService(session).signup(account_in)


@router.get("/profile", response_model=AccountPublic)
def read_profile(current_account: CurrentAccount) -> Any:
    """Get the signed-in account."""
    return current_account
