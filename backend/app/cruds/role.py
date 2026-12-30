from sqlmodel import Session, select

from app.models import Role, RoleEnum


def get_role_by_name(*, session: Session, name: RoleEnum) -> Role | None:
    return session.exec(select(Role).where(Role.name == name)).first()


def get_or_create_role(*, session: Session, name: RoleEnum) -> Role:
    role = get_role_by_name(session=session, name=name)
    if not role:
        role = Role(name=name)
        session.add(role)
        session.commit()
    return role
