# 1. Definição do Grafo (Mapa da Cidade com 10 locais)
mapa_cidade = {
    'Pizzaria': ['Praça', 'Posto'],
    'Praça': ['Pizzaria', 'Escola', 'Mercado'],
    'Posto': ['Pizzaria', 'Farmácia'],
    'Escola': ['Praça', 'Parque'],
    'Mercado': ['Praça', 'Banco'],
    'Farmácia': ['Posto', 'Hospital'],
    'Parque': ['Escola', 'Casa do Cliente'],
    'Banco': ['Mercado', 'Casa do Cliente'],
    'Hospital': ['Farmácia', 'Casa do Cliente'],
    'Casa do Cliente': ['Parque', 'Banco', 'Hospital']
}

# 2. Implementação da Busca em Profundidade (DFS)
def busca_dfs(grafo, inicio, objetivo):
    visitados = set()
    pilha = [[inicio]]
    
    while pilha:
        caminho = pilha.pop()
        vertice = caminho[-1]
        
        if vertice == objetivo:
            return caminho
            
        if vertice not in visitados:
            visitados.add(vertice)
            for vizinho in reversed(grafo.get(vertice, [])): # reversed para manter ordem visual na pilha
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                pilha.append(novo_caminho)
    return None