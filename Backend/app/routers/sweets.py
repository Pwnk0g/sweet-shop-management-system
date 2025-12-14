from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import Sweet
from ..schemas import SweetBase, SweetResponse
from ..deps import get_db

router = APIRouter(prefix="/api/sweets", tags=["sweets"])

@router.post("", response_model=SweetResponse)
def add_sweet(sweet: SweetBase, db: Session = Depends(get_db)):
    new_sweet = Sweet(**sweet.dict())
    db.add(new_sweet)
    db.commit()
    db.refresh(new_sweet)
    return new_sweet

@router.get("", response_model=list[SweetResponse])
def list_sweets(db: Session = Depends(get_db)):
    return db.query(Sweet).all()

@router.get("/search")
def search(name: str = "", db: Session = Depends(get_db)):
    return db.query(Sweet).filter(Sweet.name.contains(name)).all()

@router.put("/{id}", response_model=SweetResponse)
def update_sweet(id: int, sweet: SweetBase, db: Session = Depends(get_db)):
    db_sweet = db.get(Sweet, id)
    if not db_sweet:
        raise HTTPException(404, "Sweet not found")

    for key, value in sweet.dict().items():
        setattr(db_sweet, key, value)

    db.commit()
    return db_sweet

@router.delete("/{id}")
def delete_sweet(id: int, db: Session = Depends(get_db)):
    sweet = db.get(Sweet, id)
    if not sweet:
        raise HTTPException(404, "Sweet not found")

    db.delete(sweet)
    db.commit()
    return {"message": "Deleted"}

@router.post("/{id}/purchase")
def purchase(id: int, db: Session = Depends(get_db)):
    sweet = db.get(Sweet, id)
    if sweet.quantity <= 0:
        raise HTTPException(400, "Out of stock")

    sweet.quantity -= 1
    db.commit()
    return sweet

@router.post("/{id}/restock")
def restock(id: int, amount: int, db: Session = Depends(get_db)):
    sweet = db.get(Sweet, id)
    sweet.quantity += amount
    db.commit()
    return sweet
