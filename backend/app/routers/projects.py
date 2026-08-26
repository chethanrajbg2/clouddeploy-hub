from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from app.database.connection import SessionLocal

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


@router.get("/")
def get_projects():
    db = SessionLocal()

    try:
        result = db.execute(
            text("""
                SELECT id, project_name, cloud_provider, status
                FROM projects
                ORDER BY id
            """)
        )

        projects = []

        for row in result:
            projects.append({
                "id": row.id,
                "project_name": row.project_name,
                "cloud_provider": row.cloud_provider,
                "status": row.status
            })

        return projects

    finally:
        db.close()


@router.post("/")
def create_project(
    project_name: str,
    cloud_provider: str,
    status: str = "Active"
):
    db = SessionLocal()

    try:
        db.execute(
            text("""
                INSERT INTO projects
                (project_name, cloud_provider, status)
                VALUES (:project_name, :cloud_provider, :status)
            """),
            {
                "project_name": project_name,
                "cloud_provider": cloud_provider,
                "status": status
            }
        )

        db.commit()

        return {
            "message": "Project created successfully",
            "project_name": project_name
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        db.close()