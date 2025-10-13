from fastapi import FastAPI
import funcao

#Rodar fastapi = python -m uvicorn api:app --reload

#Testar as rotas no fastapi
# /docs > documentação Swagger
# /redot > Documentação Redoc

app = FastAPI(title="Gerenciador de Filmes")

#Get > Pegar/Listar
#Post > Enviar/Cadastrar
#Put > Atualizar
#Delete > Deletar

#APi sempre retorna dados em JSON

@app.get("/")
def home():
    return {"Mensagem": "Bem-vindo ao gerenciador de filmes"}

@app.get("/filmes")
def catalogo():
    filmes = funcao.listar_movies()
    lista = []
    for filme in filmes:
        lista.append({ 
            "Id": filme[0],
            "Titulo": filme[1],
            "Genero": filme[2],
            "Ano": filme[3],
            "Avaliação": filme[4]
            })
    return {"Filmes": lista}