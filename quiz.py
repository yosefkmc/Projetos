
import json   # Biblioteca para trabalhar com arquivos JSON
import random # Biblioteca para embaralhar perguntas e alternativas
import os     # Biblioteca para manipulação de arquivos e caminhos

# Caminhos dos arquivos JSON e variáveis globais
ARQUIVO_PERGUNTAS = "perguntas.json"
ARQUIVO_RANKING = "ranking.json"
LETRAS_ALTERNATIVAS = "ABCD"

# Funções de Banco de Dados (JSON)
def carregar_perguntas(nivel):   # carregar todas as perguntas de um nível
    try:
        # Abre o arquivo perguntas e define a configuração de leitura
        with open(ARQUIVO_PERGUNTAS, "r", encoding="utf-8") as f:
            todas_perguntas = json.load(f)
        # Filtra apenas as perguntas do nível escolhido
        perguntas_nivel = [p for p in todas_perguntas if p.get("nivel") == nivel]
        return perguntas_nivel
    except FileNotFoundError:
        print(" Arquivo perguntas.json não encontrado.")
        return []
    except json.JSONDecodeError:
        print(" Erro ao ler perguntas.json (formato inválido).")
        return []

def salvar_ranking(nome, pontos, nivel): # salvar o resultado do jogador no ranking correspondente
    try:
        # abrir o ranking existente ou criar um novo se não existir
        with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
            ranking = json.load(f)
    except:
        # Se não existir, cria um novo
        ranking = []
    
    # Adiciona o registro do jogador ao final da lista
    ranking.append({"nome": nome, "pontos": pontos, "nivel": nivel})

    # Salva de volta no arquivo JSON
    with open(ARQUIVO_RANKING, "w", encoding="utf-8") as f:
        json.dump(ranking, f, indent=2, ensure_ascii=False)


def carregar_ranking(nivel): # função para carregar o ranking de um nível específico
    try:
        with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
            ranking = json.load(f)
    except:
        return []
    
    # Filtra apenas jogadores do nível escolhido
    ranking_filtrado = [r for r in ranking if r["nivel"] == nivel]

    # Ordena em ordem decrescente de pontos
    ranking_ordenado = sorted(ranking_filtrado, key=lambda x: x["pontos"], reverse=True)

    # Retorna apenas os 3 melhores
    return ranking_ordenado[:3]

def exibir_alternativas(alternativas):
    # Exibe as alternativas embaralhadas.
    for i, (_, alternativa) in enumerate(alternativas):
        print(f"  {LETRAS_ALTERNATIVAS[i]}) {alternativa}")

def obter_resposta(qtd_alternativas):
    # Solicita resposta do jogador
    while True:
        resposta = input(f"Sua resposta ({', '.join(LETRAS_ALTERNATIVAS[:qtd_alternativas])}): ").strip().upper()
        if resposta in LETRAS_ALTERNATIVAS[:qtd_alternativas]:
            return LETRAS_ALTERNATIVAS.index(resposta)
        print("Entrada inválida, tente novamente.")

# Funções do Jogo (Quiz)
def jogar_quiz(perguntas, nivel): # executa o quiz de acordo com o nível escolhido
    print(f"\n=== NÍVEL {nivel.upper()} ===")

    # Embaralha a ordem das perguntas
    random.shuffle(perguntas)
    pontos = 0

    # Para cada pergunta do nível
    # O enumerate() é uma função do Python que percorre uma lista e, ao mesmo tempo,
    #  retorna o índice (posição) de cada item junto com o próprio item.

    for numero, pergunta in enumerate(perguntas, start=1):
        print(f"\nPergunta {numero}: {pergunta['pergunta']}")

        # Embaralha as alternativas
        alternativas = list(enumerate(pergunta["alternativas"]))
        random.shuffle(alternativas)

        # Descobre a posição correta após embaralhar
        indice_correto_original = pergunta["correta"]
        for novo_indice, (indice_original, alternativa) in enumerate(alternativas):
            if indice_original == indice_correto_original:
                indice_correto = novo_indice
                break
        exibir_alternativas(alternativas)
        escolha = obter_resposta(len(alternativas))
        # Verifica se acertou e adiciona 1 ponto se correto
        if escolha == indice_correto:
            print(" Correto!")
            pontos += 1
        else:
            resposta_correta = alternativas[indice_correto][1]
            print(f" Errado! Resposta correta: {resposta_correta}")
    return pontos

# Programa Principal

def main():  # Função principal que controla o fluxo do jogo
    print("=== QUIZ DE PERGUNTAS ===")
    print("Escolha um nível de dificuldade:")
    print("1) Fácil\n2) Médio\n3) Difícil")
    niveis = {"1": "facil", "2": "medio", "3": "dificil"}

    # Seleção de nível
    while True:
        escolha = input("Digite o número do nível: ").strip()
        nivel = niveis.get(escolha)
        if nivel:
            break
        print("Opção inválida, tente novamente.")

    # Carregar perguntas do nível escolhido
    perguntas = carregar_perguntas(nivel)
    if not perguntas:
        print(f" Nenhuma pergunta encontrada para o nível {nivel}.")
        return

    # Executa o quiz
    pontos = jogar_quiz(perguntas, nivel)

    # Mostra resultado final
    print(f"\n=== FIM DO QUIZ ({nivel.upper()}) ===")
    print(f"Pontuação final: {pontos}/{len(perguntas)}")

    # Pede nome do jogador
    nome = input("Digite seu nome para salvar no ranking: ").strip()

    # Salva no ranking
    salvar_ranking(nome, pontos, nivel)

    # Mostra o top 3 do nível escolhido
    print(f"\n Top 3 - Nível {nivel.upper()}:")
    top3 = carregar_ranking(nivel)
    for posicao, jogador in enumerate(top3, start=1):
        print(f"{posicao}º - {jogador['nome']} ({jogador['pontos']} pontos)")


if __name__ == "__main__":
    main()
#  Esse padrão é usado para evitar que código seja executado automaticamente 
# quando o arquivo for importado como módulo. É uma boa prática em Python.

'''Fluxo Completo (Resumido)

Usuário escolhe nível → (main).

Carrega perguntas → (carregar_perguntas).

Roda o quiz → (jogar_quiz).

Calcula pontos → retorna para main.

Usuário digita nome → salva no ranking (salvar_ranking).

Mostra Top 3 do nível → (carregar_ranking).'''