# --- Meu Primeiro Registro em TXT ---

# 1. Coletando os dados (Eles já dominam isso)
nome_aluno = input("Digite o nome do aluno: ")
nota_aluno = input("Digite a nota: ")

# 2. A Mágica de Salvar (A novidade)
# O "a" significa Append (adicionar ao final do arquivo sem apagar o que já existe)
with open("historico_notas.txt", "a") as arquivo:
    
    # Montando a frase que será salva
    linha = f"Aluno(a): {nome_aluno} | Nota final: {nota_aluno}\n"
    
    # Escrevendo no bloco de notas
    arquivo.write(linha)

print("Dados salvos com sucesso no arquivo historico_notas.txt!")