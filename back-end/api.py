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
    return {"filmes": lista}

@app.post("/filmes")
def adicionar_filme(titulo: str, genero: str, ano: int, avaliacao: float):
    funcao.criar_filme(titulo, genero, ano, avaliacao)
    return {"Mensagem": "Filme adicionado com sucesso"}

@app.put("/filmes/{id_filme}")
def atualizar_filme(id_filme: int, nova_avaliacao: float):
    filmes = funcao.buscar_movies(id_filme)
    if filmes:
        funcao.atualizar_filme(id_filme, nova_avaliacao)
        return {"Mensagem": "Filme atualizado com sucesso"}
    else:
        return {"Erro": "Filme não encontrado"}
    