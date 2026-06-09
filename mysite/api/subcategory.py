from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryInputSchema, SubCategoryOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/subcategory',  tags=['SubCategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@subcategory_router.post('/', response_model=SubCategoryOutSchema)
async def subcategory_create(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db


@subcategory_router.get('/', response_model=List[SubCategoryOutSchema])
async def subcategory_list(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()



@subcategory_router.get('/{subcategory_id}/', response_model=SubCategoryOutSchema)
async def subcategory_detail(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return subcategory


@subcategory_router.put('/{subcategory_id}/', response_model=dict)
async def subcategory_update(subcategory_id: int, subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory_db, subcategory_key, subcategory_value)


    db.commit()
    db.refresh(subcategory_db)
    return {'message': 'Маалымат озгорулду'}


@subcategory_router.delete('/{subcategory_id}/', response_model=dict)
async def subcategory_delete(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)

    db.delete(subcategory_db)
    db.commit()
    return {'massage': 'Маалымат удaлить болду'}
