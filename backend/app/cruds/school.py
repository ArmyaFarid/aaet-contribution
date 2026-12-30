from sqlmodel import Session, col, select

from app.models import School


def get_schools(*, session: Session) -> list[School]:
    return list(session.exec(select(School).order_by(col(School.name))).all())


def get_or_create_school(*, session: Session, code: str, name: str) -> School:
    school = session.exec(select(School).where(School.code == code)).first()
    if not school:
        school = School(code=code, name=name)
        session.add(school)
        session.commit()
    return school
