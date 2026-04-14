import json

# 1. Coletamos os dados do NOVO aluno
novo_aluno = {
    "nome": input("Digite o nome do aluno: "),
    "disciplina": input("Digite a disciplina: "),
    "nota_final": input("Digite a nota: ")
}

# 2. LER: Tentamos resgatar a lista antiga de alunos
try:
    # Tenta abrir o arquivo para leitura ("r")
    with open("turma.json", "r", encoding="utf-8") as arquivo:
        lista_de_alunos = json.load(arquivo)
        
except FileNotFoundError:
    # Se der erro porque o arquivo não existe (é o primeiro aluno), 
    # criamos uma lista vazia do zero.
    lista_de_alunos = []

# 3. ATUALIZAR: Adicionamos o novo aluno dentro da lista
lista_de_alunos.append(novo_aluno)

# 4. SALVAR: Escrevemos a lista inteira e atualizada de volta ("w")
with open("turma.json", "w", encoding="utf-8") as arquivo:
    json.dump(lista_de_alunos, arquivo, ensure_ascii=False, indent=4)

print(f"Sucesso! Agora temos {len(lista_de_alunos)} aluno(s) salvo(s).")