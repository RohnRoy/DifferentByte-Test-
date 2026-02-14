from sqlalchemy.orm import Session
from . import models, schemas

def create_user(db: Session, user:schemas.ConatctCreate):
    db_user = models.contact(name=user.name, email=user.email, message = user.message)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

