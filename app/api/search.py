from fastapi import APIRouter, Depends, HTTPException, Query

from app.core.auth import get_current_user
from app.models.user import User
from app.services.search_service import search_documents

router = APIRouter(prefix="/search", tags=["Поиск"])


@router.get("/")
def search(
    query: str = Query(..., min_length=1),
    size: int = Query(default=10, ge=1, le=100),
    current_user: User = Depends(get_current_user),
):
    """Выполняет поиск документов с учётом прав пользователя."""

    if not query.strip():
        raise HTTPException(
            status_code=400, detail="Поисковый запрос не может быть пустым"
        )

    try:
        results = search_documents(user=current_user, query=query.strip(), size=size)

        return {"total": len(results), "results": results}

    except Exception as error:
        print(f"Ошибка поиска документов: {error}")
        raise HTTPException(status_code=500, detail="Не удалось выполнить поиск")
