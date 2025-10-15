from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.get('/contact_submissions/')
async def get_contact_submissions(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_contact_submissions(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_users(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/test/')
async def get_test(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_test(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_users_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/test/id/')
async def get_test_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_test_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contact_submissions/id/')
async def get_contact_submissions_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_contact_submissions_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_users(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/contact_submissions/')
async def post_contact_submissions(raw_data: schemas.PostContactSubmissions, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_contact_submissions(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_users_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/test/id/')
async def put_test_id(raw_data: schemas.PutTestId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_test_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/contact_submissions/id/')
async def put_contact_submissions_id(raw_data: schemas.PutContactSubmissionsId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_contact_submissions_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/test/id/')
async def delete_test_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_test_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_users_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/contact_submissions/id/')
async def delete_contact_submissions_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_contact_submissions_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/test/')
async def post_test(raw_data: schemas.PostTest, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_test(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/file_upload')
async def post_file_upload(image: UploadFile, document: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_file_upload(db, resources, image, document)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

