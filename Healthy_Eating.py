alimentos = {
    1: ("Arroz (1 concha)", 130),
    2: ("Feijão (1 concha)", 90),
    3: ('Frango (1 concha)', 165),
    4: ("Bife (1 unidade)", 200),
    5: ("Salada (1 prato)", 25),
    6: ("Banana (1 unidade)", 89),
    7: ("Maçã (1 unidade)", 95),
    8: ("Pão Francês (1 unidade)", 140),
    9: ("Leite (1 copo)", 120),
    10: ("Café com açúcar (1 xícara)", 50),
    11: ("Refrigerante (1 copo)", 100),
    12: ("Chocolate (1 barra pequena)", 210),
    13: ("Macarrão (1 concha)", 371)
}

total_calorias = 0 

def mostrar_menu():
    print ("\nEscolha o que você consumiu hoje:")
    for chave, valor in alimentos.items():
        print(f"{chave} - {valor[0]} ({valor[1]} kcal)")
    print("0 - finalizar e mostrar total de calorias")

while True:
    mostrar_menu()
    try:
        escolha = int(input("Digite o número correspondente ao alimento:"))
        if escolha == 0:
            break
        elif escolha in alimentos:
            total_calorias += alimentos[escolha][1]
            print(f"Você adicionou {alimentos[escolha][0]}: {alimentos[escolha][1]} kcal")
        else:
            print("Opção Inválida. Tente novamente.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

print(f"\nTotal de calorias consumidas no dia: {total_calorias} kcal")
