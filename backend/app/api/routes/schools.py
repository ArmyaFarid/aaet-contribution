from typing import Any

from fastapi import APIRouter

from app import cruds
from app.api.deps import SessionDep
from app.schemas.school import SchoolsPublic

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("", response_model=SchoolsPublic)
def read_schools(session: SessionDep) -> Any:
    """List the schools (public: used by the sign-up and login forms)."""
    schools = cruds.get_schools(session=session)
    return {"data": schools, "count": len(schools)}
