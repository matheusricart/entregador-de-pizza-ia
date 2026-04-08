# --- PARTE DO INTEGRANTE A ---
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

# --- PARTE DO INTEGRANTE B ---
# 3. Implementação da Busca em Largura (BFS)
def busca_bfs(grafo, inicio, objetivo):
    visitados = set()
    fila = [[inicio]]
    
    while fila:
        caminho = fila.pop(0)
        vertice = caminho[-1]
        
        if vertice == objetivo:
            return caminho
            
        if vertice not in visitados:
            visitados.add(vertice)
            for vizinho in grafo.get(vertice, []):
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                fila.append(novo_caminho)
    return None

# 4. Menu de Interação
def menu():
    print("🍕 Sistema de Entrega de Pizza 🍕")
    print("Origem: Pizzaria | Destino: Casa do Cliente\n")
    print("Escolha o algoritmo de roteamento:")
    print("1. Busca em Profundidade (DFS)")
    print("2. Busca em Largura (BFS)")
    
    opcao = input("Digite 1 ou 2: ")
    
    if opcao == '1':
        resultado = busca_dfs(mapa_cidade, 'Pizzaria', 'Casa do Cliente')
        print(f"\nCaminho encontrado (DFS): {' -> '.join(resultado)}")
    elif opcao == '2':
        resultado = busca_bfs(mapa_cidade, 'Pizzaria', 'Casa do Cliente')
        print(f"\nCaminho encontrado (BFS): {' -> '.join(resultado)}")
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    menu()