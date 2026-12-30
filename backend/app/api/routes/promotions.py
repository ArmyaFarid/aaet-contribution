from typing import Any

from fastapi import APIRouter

from app import cruds
from app.api.deps import SessionDep
from app.schemas.promotion import PromotionsPublic

router = APIRouter(prefix="/promotions", tags=["promotions"])


@router.get("", response_model=PromotionsPublic)
def read_promotions(session: SessionDep) -> Any:
    """List the promotions (public: used by the sign-up form)."""
    promotions = cruds.get_promotions(session=session)
    return {"data": promotions, "count": len(promotions)}
