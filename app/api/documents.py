from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException, Form, Depends

from app.models.user import User
from app.models.enums import AccessLevel
from app.models.document import Document

from app.core.auth import get_current_user

from app.services.access_control import (
    can_view_document,
    can_create_document,
    can_edit_document,
    can_delete_document,
)

from app.services.document_upload_service import extract_text

from app.services.document_query_service import get_all_documents, get_document_by_id

from app.services.document_storage_service import (
    save_document,
    update_document,
    delete_document,
)

from app.core.index_documents import index_single_document, delete_single_document

MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 МБ

router = APIRouter(prefix="/documents", tags=["Документы"])


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    department: str = Form(...),
    access_level: AccessLevel = Form(...),
    current_user: User = Depends(get_current_user),
):
    """Загружает документ с проверкой прав пользователя."""

    extension = Path(file.filename).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(status_code=400, detail="Поддерживаются только PDF и DOCX")

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413, detail="Размер файла не должен превышать 20 МБ"
        )

    if not content:
        raise HTTPException(status_code=400, detail="Файл пустой")

    try:
        text = extract_text(file.filename, content)
    except Exception:
        raise HTTPException(status_code=400, detail="Не удалось прочитать файл")

    if not text.strip():
        raise HTTPException(status_code=400, detail="В файле отсутствует текст")

    if not title.strip():
        raise HTTPException(
            status_code=400, detail="Название документа не может быть пустым"
        )

    if not can_create_document(current_user, department, access_level):
        raise HTTPException(
            status_code=403,
            detail="У вас нет прав на загрузку документа с указанными параметрами",
        )

    try:
        document_id = save_document(
            filename=file.filename,
            title=title.strip(),
            content=text,
            department=department,
            access_level=access_level.value,
            author_id=current_user.id,
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(status_code=500, detail="Ошибка при сохранении документа")

    try:
        index_single_document(document_id)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Документ сохранён в базе данных, но не удалось добавить его в поисковый индекс",
        )

    return {
        "message": "Документ успешно загружен",
        "document_id": document_id,
        "filename": file.filename,
        "title": title.strip(),
        "department": department,
        "access_level": access_level.value,
        "format": extension,
        "characters": len(text),
    }


@router.put("/{document_id}")
async def edit_document(
    document_id: str,
    title: str = Form(...),
    department: str = Form(...),
    access_level: AccessLevel = Form(...),
    file: UploadFile | None = File(None),
    current_user: User = Depends(get_current_user),
):
    """Редактирует документ с проверкой прав пользователя."""

    try:
        document = get_document_by_id(document_id)

        if document is None:
            raise HTTPException(status_code=404, detail="Документ не найден")

        document_model = Document(
            id=document["id"],
            title=document["title"],
            department=document["department"],
            access_level=AccessLevel(document["access_level"]),
            author_id=document["author_id"],
            content=document["content"],
        )

        if not can_edit_document(current_user, document_model):
            raise HTTPException(
                status_code=403,
                detail="У вас нет прав на редактирование этого документа",
            )

        if not can_create_document(current_user, department, access_level):
            raise HTTPException(
                status_code=403,
                detail="У вас нет прав на установку указанных параметров документа",
            )

        if not title.strip():
            raise HTTPException(
                status_code=400, detail="Название документа не может быть пустым"
            )

        filename = None
        content = None

        # Если пользователь прикрепил новый файл
        if file is not None:
            extension = Path(file.filename).suffix.lower()

            if extension not in [".pdf", ".docx"]:
                raise HTTPException(
                    status_code=400, detail="Поддерживаются только PDF и DOCX"
                )

            file_content = await file.read()

            if len(file_content) > MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=413, detail="Размер файла не должен превышать 20 МБ"
                )

            if not file_content:
                raise HTTPException(status_code=400, detail="Файл пустой")

            try:
                content = extract_text(file.filename, file_content)
            except Exception:
                raise HTTPException(status_code=400, detail="Не удалось прочитать файл")

            if not content.strip():
                raise HTTPException(status_code=400, detail="В файле отсутствует текст")

            filename = file.filename

        # Обновляем документ в SQL Server
        update_document(
            document_id=document_id,
            title=title.strip(),
            department=department,
            access_level=access_level.value,
            filename=filename,
            content=content,
        )

        # Обновляем документ в Elasticsearch
        try:
            index_single_document(document_id)

        except Exception as index_error:
            print(f"Ошибка индексации документа: {index_error}")

            # Восстанавливаем прежние данные в SQL Server
            try:
                update_document(
                    document_id=document_id,
                    title=document["title"],
                    department=document["department"],
                    access_level=document["access_level"],
                    filename=document["filename"],
                    content=document["content"],
                )

            except Exception as rollback_error:
                print(f"Ошибка восстановления документа в SQL Server: {rollback_error}")

                raise HTTPException(
                    status_code=500,
                    detail="Не удалось обновить индекс и восстановить исходные данные",
                )

            raise HTTPException(
                status_code=503,
                detail="Не удалось обновить поисковый индекс. Изменения отменены.",
            )

        return {
            "message": "Документ успешно обновлён",
            "document_id": document_id,
            "title": title.strip(),
            "department": department,
            "access_level": access_level.value,
            "file_replaced": file is not None,
        }

    except HTTPException:
        raise

    except Exception as error:
        print(f"Ошибка редактирования документа: {error}")
        raise HTTPException(status_code=500, detail="Не удалось обновить документ")


@router.get("/")
def get_documents(current_user: User = Depends(get_current_user)):
    """Возвращает только доступные пользователю документы."""

    try:
        documents = get_all_documents()

        accessible_documents = []

        for item in documents:
            document = get_document_by_id(item["id"])

            if document is None:
                continue

            document_model = Document(
                id=document["id"],
                title=document["title"],
                department=document["department"],
                access_level=AccessLevel(document["access_level"]),
                author_id=document["author_id"],
                content=document["content"],
            )

            if can_view_document(current_user, document_model):
                accessible_documents.append(item)

        return {"total": len(accessible_documents), "documents": accessible_documents}

    except Exception:
        raise HTTPException(
            status_code=500, detail="Не удалось получить список документов"
        )


@router.get("/{document_id}")
def get_document(document_id: str, current_user: User = Depends(get_current_user)):
    """Возвращает документ только при наличии прав доступа."""

    try:
        document = get_document_by_id(document_id)

        if document is None:
            raise HTTPException(status_code=404, detail="Документ не найден")

        document_model = Document(
            id=document["id"],
            title=document["title"],
            department=document["department"],
            access_level=AccessLevel(document["access_level"]),
            author_id=document["author_id"],
            content=document["content"],
        )

        if not can_view_document(current_user, document_model):
            raise HTTPException(
                status_code=403, detail="У вас нет доступа к этому документу"
            )

        return document_model

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(status_code=500, detail="Не удалось получить документ")


@router.delete("/{document_id}")
def delete_document_route(
    document_id: str,
    current_user: User = Depends(get_current_user),
):
    """Удаляет документ с проверкой прав пользователя."""

    try:
        document = get_document_by_id(document_id)

        if document is None:
            raise HTTPException(status_code=404, detail="Документ не найден")

        document_model = Document(
            id=document["id"],
            title=document["title"],
            department=document["department"],
            access_level=AccessLevel(document["access_level"]),
            author_id=document["author_id"],
            content=document["content"],
        )

        if not can_delete_document(current_user, document_model):
            raise HTTPException(
                status_code=403, detail="У вас нет прав на удаление этого документа"
            )

        # Сначала удаляем документ из Elasticsearch
        delete_single_document(document_id)

        # Затем удаляем его из SQL Server
        try:
            delete_document(document_id)

        except Exception:
            # Если SQL Server не удалил документ,
            # восстанавливаем его в Elasticsearch
            index_single_document(document_id)
            raise

        return {
            "message": "Документ успешно удалён",
            "document_id": document_id,
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except Exception as error:
        print(f"Ошибка удаления документа: {error}")
        raise HTTPException(status_code=500, detail="Не удалось удалить документ")
