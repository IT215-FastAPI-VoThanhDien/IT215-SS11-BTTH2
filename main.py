from fastapi import FastAPI, HTTPException, Depends, Request, status
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel, Field
from datetime import datetime
import pytz

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123@localhost:3306/fastapi_db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class SmartHomePlan(Base):
    __tablename__ = "smart_home_plans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    plan_code = Column(String(50), unique=True, nullable=False)
    plan_name = Column(String(255), nullable=False)
    device_quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)

Base.metadata.create_all(bind=engine)

class SmartHomePlanCreate(BaseModel):
    plan_code: str
    plan_name: str = Field(min_length=1)
    device_quantity: int = Field(gt=0)
    price: float = Field(gt=0)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def format_response(status_code: int, message: str, error, data, path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(pytz.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    }

@app.post("/smart-home-plans", status_code=status.HTTP_201_CREATED)
def create_plan(plan: SmartHomePlanCreate, request: Request, db: Session = Depends(get_db)):
    existing_plan = db.query(SmartHomePlan).filter(SmartHomePlan.plan_code == plan.plan_code).first()
    if existing_plan:
        raise HTTPException(
            status_code=400,
            detail=format_response(400, "Plan code already exists", "Bad Request", None, request.url.path)
        )

    new_plan = SmartHomePlan(
        plan_code=plan.plan_code,
        plan_name=plan.plan_name,
        device_quantity=plan.device_quantity,
        price=plan.price
    )

    try:
        db.add(new_plan)
        db.commit()
        db.refresh(new_plan)
        
        data = {
            "id": new_plan.id,
            "plan_code": new_plan.plan_code,
            "plan_name": new_plan.plan_name,
            "device_quantity": new_plan.device_quantity,
            "price": new_plan.price
        }
        return format_response(201, "Thêm gói thiết bị thành công", None, data, request.url.path)
    
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=format_response(500, "Lỗi hệ thống", str(e), None, request.url.path)
        )

@app.get("/smart-home-plans")
def get_all_plans(request: Request, db: Session = Depends(get_db)):
    plans = db.query(SmartHomePlan).all()
    data = [
        {
            "id": p.id,
            "plan_code": p.plan_code,
            "plan_name": p.plan_name,
            "device_quantity": p.device_quantity,
            "price": p.price
        } for p in plans
    ]
    return format_response(200, "Lấy danh sách thành công", None, data, request.url.path)

@app.get("/smart-home-plans/{plan_id}")
def get_plan_detail(plan_id: int, request: Request, db: Session = Depends(get_db)):
    plan = db.query(SmartHomePlan).filter(SmartHomePlan.id == plan_id).first()
    
    if not plan:
        raise HTTPException(
            status_code=404,
            detail=format_response(404, "Plan not found", "Not Found", None, request.url.path)
        )

    data = {
        "id": plan.id,
        "plan_code": plan.plan_code,
        "plan_name": plan.plan_name,
        "device_quantity": plan.device_quantity,
        "price": plan.price
    }
    return format_response(200, "Lấy chi tiết thành công", None, data, request.url.path)from fastapi import FastAPI, HTTPException, Depends, Request, status
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel, Field
from datetime import datetime
import pytz

SQLALCHEMY_DATABASE_URL = "sqlite:///./smarthome.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class SmartHomePlan(Base):
    __tablename__ = "smart_home_plans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    plan_code = Column(String(50), unique=True, nullable=False)
    plan_name = Column(String(255), nullable=False)
    device_quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)

Base.metadata.create_all(bind=engine)

class SmartHomePlanCreate(BaseModel):
    plan_code: str
    plan_name: str = Field(min_length=1)
    device_quantity: int = Field(gt=0)
    price: float = Field(gt=0)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def format_response(status_code: int, message: str, error, data, path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(pytz.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    }

@app.post("/smart-home-plans", status_code=status.HTTP_201_CREATED)
def create_plan(plan: SmartHomePlanCreate, request: Request, db: Session = Depends(get_db)):
    existing_plan = db.query(SmartHomePlan).filter(SmartHomePlan.plan_code == plan.plan_code).first()
    if existing_plan:
        raise HTTPException(
            status_code=400,
            detail=format_response(400, "Plan code already exists", "Bad Request", None, request.url.path)
        )

    new_plan = SmartHomePlan(
        plan_code=plan.plan_code,
        plan_name=plan.plan_name,
        device_quantity=plan.device_quantity,
        price=plan.price
    )

    try:
        db.add(new_plan)
        db.commit()
        db.refresh(new_plan)
        
        data = {
            "id": new_plan.id,
            "plan_code": new_plan.plan_code,
            "plan_name": new_plan.plan_name,
            "device_quantity": new_plan.device_quantity,
            "price": new_plan.price
        }
        return format_response(201, "Thêm gói thiết bị thành công", None, data, request.url.path)
    
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=format_response(500, "Lỗi hệ thống", str(e), None, request.url.path)
        )

@app.get("/smart-home-plans")
def get_all_plans(request: Request, db: Session = Depends(get_db)):
    plans = db.query(SmartHomePlan).all()
    data = [
        {
            "id": p.id,
            "plan_code": p.plan_code,
            "plan_name": p.plan_name,
            "device_quantity": p.device_quantity,
            "price": p.price
        } for p in plans
    ]
    return format_response(200, "Lấy danh sách thành công", None, data, request.url.path)

@app.get("/smart-home-plans/{plan_id}")
def get_plan_detail(plan_id: int, request: Request, db: Session = Depends(get_db)):
    plan = db.query(SmartHomePlan).filter(SmartHomePlan.id == plan_id).first()
    
    if not plan:
        raise HTTPException(
            status_code=404,
            detail=format_response(404, "Plan not found", "Not Found", None, request.url.path)
        )

    data = {
        "id": plan.id,
        "plan_code": plan.plan_code,
        "plan_name": plan.plan_name,
        "device_quantity": plan.device_quantity,
        "price": plan.price
    }
    return format_response(200, "Lấy chi tiết thành công", None, data, request.url.path)