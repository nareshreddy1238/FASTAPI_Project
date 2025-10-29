from fastapi import APIRouter, status, Response, HTTPException
from typing import List
from starlette.status import HTTP_404_NOT_FOUND

from .login import get_current_user
from ..database import get_db
from .. import models, schemas
from fastapi.params import Depends
from sqlalchemy.orm import Session


router = APIRouter(
    tags=['Products'],
    prefix="/product"
)

@router.delete('/{id}')
def delete(id, db: Session = Depends(get_db)):
    db.query(models.Product).filter(models.Product.id == id).delete(synchronize_session=False)
    db.commit()
    return {'Product Id Deleted'}

@router.put('/{id}')
def delete(id, request: schemas.Product, db: Session = Depends(get_db)):
    prod = db.query(models.Product).filter(models.Product.id == id)
    if not prod.first():
        pass
    prod.update(request.model_dump())
    db.commit()
    return {'Product Successfully Updated'}

@router.get('/{id}', response_model=schemas.DisplayProduct)
def product(id, response: Response,db: Session = Depends(get_db)):
    prod = db.query(models.Product).filter(models.Product.id == id).first()
    if not prod:
        # response.status_code = status.HTTP_404_NOT_FOUND
        raise HTTPException(status_code=HTTP_404_NOT_FOUND,
                            detail='Product Not Found')
    return prod

@router.get('/', response_model=List[schemas.DisplayProduct])
def products(db: Session = Depends(get_db),current_user:schemas.User = Depends(get_current_user)):
    prod = db.query(models.Product).all()
    return prod

@router.post('/', status_code=status.HTTP_201_CREATED)
def add(request: schemas.Product, db: Session = Depends(get_db)):
    new_product = models.Product(name=request.name,
                                 description=request.description,
                                 price=request.price,
                                 seller_id=1)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return request