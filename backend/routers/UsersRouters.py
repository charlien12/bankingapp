from fastapi import APIRouter
from controller import TestController
router=APIRouter(prefix="",tags=["Test"])
@router.get("/welcome")
def welcome():
    return TestController.welcome_service()

@router.get("/testdb")
def welcome():
    return TestController.health_check_service()