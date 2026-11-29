import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, get_owned_dataset
from app.database.session import get_db
from app.models.dataset import Dataset
from app.models.report import Report
from app.models.user import User
from app.schemas.report import ReportCreateRequest, ReportOut
from app.services.report_service import generate_pdf_report
from app.services.storage import storage_service
from app.utils.helpers import get_role_map, load_dataset_dataframe

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.post("/{dataset_id}", response_model=ReportOut, status_code=status.HTTP_201_CREATED)
def create_report(
    payload: ReportCreateRequest = ReportCreateRequest(),
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    title = (payload.title or f"{dataset.name} Executive Report").strip()
    pdf_bytes = generate_pdf_report(dataset.name, df, role_map, title)

    uid = uuid.uuid4().hex[:10]
    key = f"reports/{current_user.id}/{dataset.id}_{uid}_report.pdf"
    stored_path = storage_service.save_bytes(key, pdf_bytes)

    report = Report(
        user_id=current_user.id,
        dataset_id=dataset.id,
        title=title,
        report_path=stored_path,
        status="Completed",
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


@router.get("", response_model=List[ReportOut])
def list_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Report)
        .filter(Report.user_id == current_user.id)
        .order_by(Report.created_at.desc())
        .all()
    )


@router.get("/{report_id}/download")
def download_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    if report.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    pdf_bytes = storage_service.read_bytes(report.report_path)
    safe_name = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in report.title)
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{safe_name}.pdf"'},
    )
