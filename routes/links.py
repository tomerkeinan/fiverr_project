from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from models import Link, Click
from schemas import LinkCreate, LinkResponse, LinkStats, MonthlyStat
from utils import generate_short_code, validate_click
from Constants import *
from fastapi.responses import RedirectResponse
from typing import List, Dict, Any, cast

router = APIRouter()

@router.post("/links", response_model=LinkResponse)
def create_short_link(link_data: LinkCreate, db: Session = Depends(get_db)):
    existing_link = db.query(Link).filter(
        Link.original_url == link_data.original_url,
        Link.seller_id == link_data.seller_id
    ).first()

    if existing_link:
        return existing_link

    for _ in range(MAX_TRIES_TO_GENERATE_CODE):
        code = generate_short_code()
        if not db.query(Link).filter(Link.short_code == code).first():
            new_link = Link(
                short_code=code,
                original_url=link_data.original_url,
                seller_id=link_data.seller_id
            )
            db.add(new_link)
            db.commit()
            db.refresh(new_link)
            return new_link
            
    raise HTTPException(status_code=500, detail=FAILED_TO_GENERATE_CODE_ERR_MSG)

def fetch_paginated_links(db: Session, skip: int, limit: int) -> List[Link]:
    return cast(List[Link], cast(object, db.query(Link).offset(skip).limit(limit).all()))

def fetch_click_stats(db: Session, short_codes: List[str]) -> List[Any]:
    return db.query(
        Click.short_code,
        func.to_char(Click.created_at, 'YYYY-MM').label('month'),
        func.count(Click.id).label('count')
    ).filter(
        Click.short_code.in_(short_codes)
    ).group_by(
        Click.short_code,
        func.to_char(Click.created_at, 'YYYY-MM')
    ).all()

def process_stats_map(stats_query: List[Any]) -> Dict[str, Dict[str, Any]]:
    stats_map = {}
    for sc, month, count in stats_query:
        if sc not in stats_map:
            stats_map[sc] = {"total": 0, "months": []}
        
        stats_map[sc]["total"] += count
        stats_map[sc]["months"].append(MonthlyStat(month=month, count=count))
    return stats_map

def build_stats_response(links: List[Link], stats_map: Dict[str, Dict[str, Any]]) -> List[LinkStats]:
    response = []
    for link in links:
        link_stat = stats_map.get(str(link.short_code), {"total": 0, "months": []})
        response.append(LinkStats(
            short_code=str(link.short_code),
            original_url=str(link.original_url),
            total_clicks=link_stat["total"],
            total_earnings=link_stat["total"] * 0.05,
            monthly_stats=link_stat["months"]
        ))
    return response

@router.get("/stats", response_model=List[LinkStats])
def get_stats(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    links = fetch_paginated_links(db, skip, limit)
    
    if not links:
        return []

    short_codes = [str(link.short_code) for link in links]
    stats_query = fetch_click_stats(db, short_codes)
    stats_map = process_stats_map(stats_query)
    
    return build_stats_response(links, stats_map)

@router.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.short_code == short_code).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")

    if validate_click():
        click = Click(short_code=short_code)
        db.add(click)
        db.commit()

    return RedirectResponse(url=str(link.original_url))
