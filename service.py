from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import MenuItem


def create_menu_item(item, db: Session):
    try:
        exist = db.query(MenuItem).filter(
            MenuItem.dish_code == item.dish_code
        ).first()

        if exist:
            raise HTTPException(400, "Dish code already exists")

        menu_item = MenuItem(**item.model_dump())

        db.add(menu_item)
        db.commit()
        db.refresh(menu_item)

        return menu_item

    except:
        db.rollback()
        raise
    
def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()

def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()

def update_menu_item(item_id: int, item_update, db: Session):
    try:
        item = db.query(MenuItem).filter(
            MenuItem.id == item_id
        ).first()

        if not item:
            raise HTTPException(404, "Menu item not found")

        if item_update.dish_code:
            exist = db.query(MenuItem).filter(
                MenuItem.dish_code == item_update.dish_code,
                MenuItem.id != item_id
            ).first()

            if exist:
                raise HTTPException(400, "Dish code already exists")

        data = item_update.model_dump(exclude_unset=True)

        for key, value in data.items():
            setattr(item, key, value)

        db.commit()
        db.refresh(item)

        return item

    except:
        db.rollback()
        raise
    
def delete_menu_item(item_id: int, db: Session):
    try:
        item = db.query(MenuItem).filter(
            MenuItem.id == item_id
        ).first()

        if not item:
            raise HTTPException(404, "Menu item not found")

        db.delete(item)
        db.commit()

    except:
        db.rollback()
        raise