from fastapi import FastAPI
import funcao

# Como executar o fastapi
# cd .\back-end\
# python -m uvicorn main:app --reload

app = FastAPI(title="Gerenciador de filmes")

#Criando uma rota 
@app.get("/")
def home():
    return {"mensagem": "Bem-vindo ao derencidor de filmes"}

@app.post("/filmes")
def criar_filmes(titulo: str, genero: str, ano: int, nota: float):
    funcao.cadastrar_filme(titulo, genero, ano, nota)
    return {"200": "Filme cadastrado com sucesso!"}