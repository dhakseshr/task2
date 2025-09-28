if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from models import Player, Team, Match

app = FastAPI(title="Cricket Stats API", description="RESTful API for cricket statistics.")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/players")
def get_players(team: str = Query(None), db: Session = Depends(get_db)):
    query = db.query(Player)
    if team:
        query = query.filter(Player.team == team)
    return [player.__dict__ for player in query.all()]

@app.get("/players/{player_id}")
def get_player(player_id: int, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    return player.__dict__

@app.get("/teams")
def get_teams(db: Session = Depends(get_db)):
    return [team.__dict__ for team in db.query(Team).all()]

@app.get("/matches")
def get_matches(db: Session = Depends(get_db)):
    return [match.__dict__ for match in db.query(Match).all()]