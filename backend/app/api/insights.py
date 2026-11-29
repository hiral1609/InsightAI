from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_owned_dataset
from app.database.session import get_db
from app.models.dataset import Dataset
from app.schemas.insights import ChatRequest, ChatResponse, InsightsResponse
from app.services.llm_service import answer_analytics_question, generate_business_insights
from app.utils.helpers import get_role_map, load_dataset_dataframe

router = APIRouter(prefix="/api", tags=["AI Insights & Chat"])


@router.post("/insights/{dataset_id}", response_model=InsightsResponse)
def get_ai_insights(
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    result = generate_business_insights(df, role_map)
    return InsightsResponse(dataset_id=dataset.id, **result)


@router.post("/chat/{dataset_id}", response_model=ChatResponse)
def ask_insight_ai(
    payload: ChatRequest,
    dataset: Dataset = Depends(get_owned_dataset),
    db: Session = Depends(get_db),
):
    df = load_dataset_dataframe(dataset)
    role_map = get_role_map(dataset, db)
    result = answer_analytics_question(df, role_map, payload.question)
    return ChatResponse(dataset_id=dataset.id, **result)
