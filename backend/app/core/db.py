from sqlmodel import Session, create_engine

from app import cruds
from app.core.config import settings
from app.models import RoleEnum

engine = create_engine(str(settings.SQLALCHEMY_DATABASE_URI))


def init_db(session: Session) -> None:
    """Seed reference data. Tables are created by Alembic. Safe to run repeatedly."""
    cruds.get_or_create_school(
        session=session, code="PMK", name="Prytanee militaire de kadiogo"
    )
    cruds.get_or_create_promotion(
        session=session, name="Promo regionalisation", year=2014
    )
    for role in RoleEnum:
        cruds.get_or_create_role(session=session, name=role)
