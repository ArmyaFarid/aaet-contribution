from sqlmodel import Session, col, select

from app.models import Promotion


def get_promotions(*, session: Session) -> list[Promotion]:
    statement = select(Promotion).order_by(
        col(Promotion.year).desc(), col(Promotion.name)
    )
    return list(session.exec(statement).all())


def get_or_create_promotion(*, session: Session, name: str, year: int) -> Promotion:
    promotion = session.exec(
        select(Promotion).where(Promotion.name == name, Promotion.year == year)
    ).first()
    if not promotion:
        promotion = Promotion(name=name, year=year)
        session.add(promotion)
        session.commit()
    return promotion
