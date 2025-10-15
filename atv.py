# Peça a média final de um aluno e exiba o resultado conforme as regras: média ≥ 7 → “Aprovado”, média entre 5 e 6.9 → “Recuperação”, média < 5 → “Reprovado.”
media = int(input("insira sua media "))

if media > 10:
    print("porfavor inserir nota correta")
elif media >= 7 and media == 10:
    print("Aprovado")
elif media <= 6.9 and media == 5:
    print("Recuperação")
else:
    print("Reprovado") 