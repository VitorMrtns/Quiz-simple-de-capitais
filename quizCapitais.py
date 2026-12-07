import random

capitais = {
    "facil": {
        "Brasil": "Brasilia",
        "França": "Paris",
        "Portugal": "Lisboa",
        "Argentina": "Buenos Aires",
        "Japao": "Toquio",
        "Italia": "Roma",
        "Noruega": "Oslo",
        "Grecia": "Atenas",
        "Estados Unidos": "Washington",
        "Mexico": "Cidade do Mexico"
    },

    "medio": {
        "Uruguai": "Montevideu",
        "Ucrania": "Kiev",
        "Belgica": "Bruxelas",
        "Canada": "Ottawa",
        "Australia": "Camberra",
        "Suiça": "Berna",
        "Romenia": "Bucareste",
        "Eslovenia": "Liubliana",
        "Letonia": "Riga",
        "Indonesia": "Jacarta"
    },

    "dificil": {
        "Belarus": "Minsk",
        "Filipinas": "Manila",
        "Nova Zelandia": "Wellington",
        "Bulgaria": "Sofia",
        "Estonia": "Talin",
        "Nigeria": "Abuja",
        "Nepal": "Katmandu",
        "Mongolia": "Ulan Bator",
        "Vietna": "Hanoi",
        "Jamaica": "Kingston"
    },
}

modos = {
    1: "facil",
    2: "medio",
    3: "dificil"
}

def iniciar():

    print("- Responda 10 perguntas sobre capitais de diversos países! -")

    for num, modo in modos.items():
        print(f"{num} - {modo}")

    modo_escolhido = input("Escolha uma das categorias para iniciar: ").lower().strip()

    for num, modo in modos.items():
        if modo_escolhido == modo or modo_escolhido == str(num):
            perguntar(modo)
            return

    print("Categoria inválida!")

def perguntar(modo):

    acertos = 0
    paises = list(capitais[modo].items())

    random.shuffle(paises) #embaralhar a lista

    for pais, capital in paises:
        resposta = input(f"Qual a capital do(a) {pais}? ")

        if resposta.lower().strip() == capital.lower():
            acertos += 1
            print("Acertou!")

        else:
            print("Você errou...")

    porcentagem = (acertos / len(paises)) * 100
    print(f"Fim das perguntas! Você acertou {porcentagem:.0f}% das perguntas!")

iniciar()
