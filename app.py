from fastapi import FastAPI
app=FastAPI(title='PlanetaryAgents')
@app.get('/api/health')
def h(): return {'status':'ok','node':'PlanetaryAgents'}
