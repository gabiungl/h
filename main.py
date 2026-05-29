from fastapi import FastAPI
from pydantic import BaseModel
import csv
import os

app = FastAPI()

#criar o arquivos cvc
file_path1 = "Clientes.csv"
file_path2 = "Produtos.csv"
file_path3 = "OrdemDeVendas.csv"

#///////////////csv Clientes//////////////////////
if not os.path.exists(file_path1):    
    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')
    
#//////////////////////Base model Clientes////////////////////////
class Cliente(BaseModel):
    id: int
    nome: str
    sobrenome: str
    data_de_nascimento: str
    cpf: str

#/////////////////////Verificação ID clientes////////////////////////
def validacao_cliente(file_path1, id_procurado, id_ignorado=None):
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            if id_ignorado != None and row[0] == str(id_ignorado):
                continue
            if row[0] == str(id_procurado):
                return True
    return False

#/////////////////////Clientes////////////////////////
@app.get("/clientes")
def clientes():
    Clientes = {}
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = {"NOME": row[1], "SOBRENOME": row[2], "DATA DE NASCIMENTO": row[3], "CPF": row[4]}

    return Clientes

@app.get("/clientes/{clientes_id}")
def read_client(clientes_id:str):
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == clientes_id:
                return {row[0]: {"NOME": row[1], "SOBRENOME": row[2], "DATA DE NASCIMENTO": row[3], "CPF": row[4]}}
            
    return {"ERRO":"ID não localizado"}


@app.post("/add_cliente")
async def add_cliente(cliente:Cliente):
    if validacao_cliente(file_path1, cliente.id):
        return {"ERRO": "ID já cadastrado"}

    data = [
        ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
    ]

    Clientes = {}

    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)

    novo = [cliente.id, cliente.nome, cliente.sobrenome, cliente.data_de_nascimento, cliente.cpf]
    data.append(novo)

    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = {"NOME": row[1], "SOBRENOME": row[2], "DATA DE NASCIMENTO": row[3], "CPF": row[4]}

    return Clientes

@app.put("/edit_cliente/{id_atual}")
async def edit_cliente(id_atual:str, cliente:Cliente):
    if validacao_cliente(file_path1, cliente.id, id_atual):
        return {"ERRO": "Novo ID já cadastrado"}

    data = [
        ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
    ]
    
    Clientes = {}

    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
        
    cont = False
    for linha in data:
        if linha[0] == str(id_atual):
            linha[0] = str(cliente.id)
            linha[1] = cliente.nome
            linha[2] = cliente.sobrenome
            linha[3] = cliente.data_de_nascimento
            linha[4] = cliente.cpf
            cont = True
            break
        
    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = {"NOME": row[1], "SOBRENOME": row[2], "DATA DE NASCIMENTO": row[3], "CPF": row[4]}

    return Clientes

@app.delete("/del_cliente/{cliente_id}")
def del_cliente(cliente_id:str):
    data = [
        ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
    ]
    
    Clientes = {}

    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
    
    cont = False
    for linha in data:
        if linha[0] == cliente_id:
            data.pop(data.index(linha))
            cont = True

    if cont != True:
        return {"ERRO":"ID informado não existe"}        
    
    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:  
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = {"NOME": row[1], "SOBRENOME": row[2], "DATA DE NASCIMENTO": row[3], "CPF": row[4]}

    return Clientes

#/////////////////////Produtos////////////////////////

#///////////////csv Produtos//////////////////////
if not os.path.exists(file_path2):
    with open(file_path2, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID", "NOME", "FORNECEDOR", "QUANTIDADE"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')

#//////////////////////Base model Produtos////////////////////////
class Produto(BaseModel):
    id: int
    nome: str
    fornecedor: str
    quantidade: int

#/////////////////////Verificação ID produtos////////////////////////
def validacao_produto(file_path2, id_procurado, id_ignorado=None):
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if not row or row[0] == 'ID':
                continue
            if id_ignorado != None and row[0] == str(id_ignorado):
                continue
            if row[0] == str(id_procurado):
                return True
    return False

#/////////////////////metodos produtos////////////////////////
@app.get("/produtos")
def produtos():
    Produtos = {}
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Produtos[row[0]] = {"NOME": row[1], "FORNECEDOR": row[2], "QUANTIDADE": row[3]}

    return Produtos

@app.get("/produtos/{produtos_id}")
def read_produto(produtos_id:str):
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == produtos_id:
                return {row[0]: {"NOME": row[1], "FORNECEDOR": row[2], "QUANTIDADE": row[3]}}
            
    return {"ERRO":"ID não localizado"}


@app.post("/add_produto")
async def add_produto(produto:Produto):
    if validacao_produto(file_path2, produto.id):
        return {"ERRO": "ID já cadastrado"}

    data = [
        ["ID", "NOME", "FORNECEDOR", "QUANTIDADE"]
    ]

    Produtos = {}

    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)

    novo = [produto.id, produto.nome, produto.fornecedor, produto.quantidade]
    data.append(novo)

    with open(file_path2, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Produtos[row[0]] = {"NOME": row[1], "FORNECEDOR": row[2], "QUANTIDADE": row[3]}

    return Produtos

@app.put("/edit_produto/{id_atual}")
async def edit_produto(id_atual:str, produto:Produto):
    if validacao_produto(file_path2, produto.id, id_atual):
        return {"ERRO": "Novo ID já cadastrado"}

    data = [
        ["ID", "NOME", "FORNECEDOR", "QUANTIDADE"]
    ]
    
    Produtos = {}

    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
        
    cont = False
    for linha in data:
        if linha[0] == str(id_atual):
            linha[0] = str(produto.id)
            linha[1] = produto.nome
            linha[2] = produto.fornecedor
            linha[3] = produto.quantidade
            cont = True
            break
        
    with open(file_path2, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Produtos[row[0]] = {"NOME": row[1], "FORNECEDOR": row[2], "QUANTIDADE": row[3]}

    return Produtos

@app.delete("/del_produto/{produto_id}")
def del_produto(produto_id:str):
    data = [
        ["ID", "NOME", "FORNECEDOR", "QUANTIDADE"]
    ]
    
    Produtos = {}

    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
    
    cont = False
    for linha in data:
        if linha[0] == produto_id:
            data.pop(data.index(linha))
            cont = True

    if cont != True:
        return {"ERRO":"ID informado não existe"}        
    
    with open(file_path2, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path2, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:  
            if row[0] == 'ID':
                continue
            else:
                Produtos[row[0]] = {"NOME": row[1], "FORNECEDOR": row[2], "QUANTIDADE": row[3]}
    return Produtos


#///////////////csv OrdemDeVendas//////////////////////
if not os.path.exists(file_path3):
    with open(file_path3, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID DA ORDEM", "CLIENTE", "PRODUTO"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')

#/////////////////////Base model OrdemDeVendas////////////////////////
class OrdemDeVendas(BaseModel):
    id_da_ordem: int
    cliente: int
    produto: int

#/////////////////////Verificação ID ordemdevendas////////////////////////
def validacao_ordem(file_path3, id_procurado, id_ignorado=None):
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if not row or row[0] == 'ID':
                continue
            if id_ignorado != None and row[0] == str(id_ignorado):
                continue
            if row[0] == str(id_procurado):
                return True
    return False

#/////////////////////metodos ordemde vendas////////////////////////
@app.get("/ordemdevendas")
def ordem_de_vendas():
    OrdemDeVendas = {}
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                OrdemDeVendas[row[0]] = {"ID DA ORDEM": row[0], "CLIENTE": row[1], "PRODUTO": row[2]}

    return OrdemDeVendas

@app.get("/ordemdevendas/{ordem_id}")
def read_ordem(ordem_id:str):
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == ordem_id:
                return {"ID DA ORDEM": row[0], "CLIENTE": row[1], "PRODUTO": row[2]}
            
    return {"ERRO":"ID não localizado"}


@app.post("/add_ordem")
async def add_ordem(ordem:OrdemDeVendas):
    if validacao_ordem(file_path3, ordem.id_da_ordem):
        return {"ERRO": "ID já cadastrado"}

    data = [
        ["ID DA ORDEM", "CLIENTE", "PRODUTO"]
    ]

    OrdemDeVendas = {}

    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                data.append(row)

    novo = [ordem.id_da_ordem, ordem.cliente, ordem.produto]
    data.append(novo)

    with open(file_path3, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                OrdemDeVendas[row[0]] = {"ID DA ORDEM": row[0], "CLIENTE": row[1], "PRODUTO": row[2]}

    return OrdemDeVendas

@app.put("/edit_ordem/{id_atual}")
async def edit_ordem(id_atual:str, ordem:OrdemDeVendas):
    if validacao_ordem(file_path3, ordem.id_da_ordem, id_atual):
        return {"ERRO": "Novo ID já cadastrado"}

    data = [
        ["ID DA ORDEM", "CLIENTE", "PRODUTO"]
    ]
    
    OrdemDeVendas = {}

    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                data.append(row)
        
    cont = False
    for linha in data:
        if linha[0] == str(id_atual):
            linha[0] = str(ordem.id_da_ordem)
            linha[1] = ordem.cliente
            linha[2] = ordem.produto
            cont = True
            break
        
    with open(file_path3, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                OrdemDeVendas[row[0]] = {"ID DA ORDEM": row[0], "CLIENTE": row[1], "PRODUTO": row[2]}
    return OrdemDeVendas

@app.delete("/del_ordem/{ordem_id}")
def del_ordem(ordem_id:str):
    data = [
        ["ID DA ORDEM", "CLIENTE", "PRODUTO"]
    ]
    
    OrdemDeVendas = {}

    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                data.append(row)
    
    cont = False
    for linha in data:
        if linha[0] == ordem_id:
            data.pop(data.index(linha))
            cont = True

    if cont != True:
        return {"ERRO":"ID informado não existe"}        
    
    with open(file_path3, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path3, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:  
            if row[0] == 'ID DA ORDEM':
                continue
            else:
                OrdemDeVendas[row[0]] = {"ID DA ORDEM": row[0], "CLIENTE": row[1], "PRODUTO": row[2]}
    return OrdemDeVendas