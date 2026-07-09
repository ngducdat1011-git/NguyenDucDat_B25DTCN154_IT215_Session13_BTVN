from datetime import datetime
from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schemas import MenuItemCreate, MenuItemUpdate, MenuItemResponse
from service import (
    create_menu_item,
    get_all_menu_items,
    get_menu_item,
    update_menu_item,
    delete_menu_item
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": exc.detail,
            "error": "Error",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.utcnow()
        }
    )


@app.post("/menu-items")
def create(
    item: MenuItemCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    menu_item = create_menu_item(item, db)

    return {
        "statusCode": 201,
        "message": "Thêm món ăn thành công",
        "error": None,
        "data": MenuItemResponse.model_validate(menu_item).model_dump(),
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }


@app.get("/menu-items")
def get_all(request: Request,db: Session = Depends(get_db)):
    items = get_all_menu_items(db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách món ăn thành công",
        "error": None,
        "data": [MenuItemResponse.model_validate(item).model_dump() for item in items],
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/menu-items/{item_id}")
def get_by_id(item_id: int,request: Request,db: Session = Depends(get_db)):
    item = get_menu_item(item_id, db)

    return {
        "statusCode": 200,
        "message": "Lấy món ăn thành công",
        "error": None,
        "data": MenuItemResponse.model_validate(item).model_dump(),
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.put("/menu-items/{item_id}")
def update( item_id: int,item_update: MenuItemUpdate,request: Request,db: Session = Depends(get_db)):
    item = update_menu_item(item_id, item_update, db)

    return {
        "statusCode": 200,
        "message": "Cập nhật món ăn thành công",
        "error": None,
        "data": MenuItemResponse.model_validate(item).model_dump(),
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.delete("/menu-items/{item_id}")
def delete(item_id: int, request: Request,db: Session = Depends(get_db)):
    delete_menu_item(item_id, db)

    return {
        "statusCode": 200,
        "message": "Xóa món ăn thành công",
        "error": None,
        "data": None,
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }