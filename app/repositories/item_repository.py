from app.infrastructure.db import SessionLocal
from app.models.item import Item


class ItemRepository:
    def list(self) -> list[Item]:
        with SessionLocal() as session:
            return session.query(Item).all()

    def get(self, item_id: int) -> Item | None:
        with SessionLocal() as session:
            return session.get(Item, item_id)

    def create(self, name: str) -> Item:
        item = Item(name=name)
        with SessionLocal() as session:
            session.add(item)
            session.commit()
            session.refresh(item)
        return item