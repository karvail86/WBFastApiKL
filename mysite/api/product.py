from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductInputSchema, ProductOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_router = APIRouter(prefix='/product',  tags=['Product'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_router.post('/', response_model=ProductOutSchema)
async def product_create(product: ProductInputSchema, db: Session = Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_router.get('/', response_model=List[ProductOutSchema])
async def product_list(db: Session = Depends(get_db)):
    return db.query(Product).all()



@product_router.get('/{product_id}/', response_model=ProductOutSchema)
async def product_detail(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id==product_id).first()
    if not product:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return product


@product_router.put('/{product_id}/', response_model=dict)
async def product_update(product_id: int, product: ProductInputSchema, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if not product_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(product_db, product_key, product_value)


    db.commit()
    db.refresh(product_db)
    return {'message': 'Маалымат озгорулду'}


@product_router.delete('/{product_id}/', response_model=dict)
async def product_delete(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if not product_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)

    db.delete(product_db)
    db.commit()
    return {'massage': 'Маалымат удaлить болду'}
