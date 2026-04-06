from fastapi import APIRouter

router = APIRouter(
    tags=["Health"]
)

@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "finance-dashboard",
        "version": "0.1.0"
    }
