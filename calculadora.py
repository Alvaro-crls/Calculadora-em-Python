import time

#Variável sem valor para não deixar o usuário utilizar a opção 2 sem que exista um resultado anterior. 
resultado = None

#LOOPING para mostrar o menu toda vez que a operação é finalizada, até que o usuário decida sair.
while True:
    print(44 * "=")
    print("             Calculadora Python")
    print(44 * "=")
    print("|1| Realizar operação\n|2| Realizar operação com resultado anterior\n|3| Sair")
    print(44 * "=")
    
    #Obriga o usuário a digitar uma opção válida
    opcao = int(input("Digite a opção aqui:"))
    while opcao not in [1, 2, 3]:
        opcao = int(input("Opção inválida. Digite uma opção válida aqui:"))
    
    
#Valida o que o usuário deseja.
    if opcao == 1:
        numero1 = float(input("Digite o primeiro número:"))
        operacao = int(input("|1| Adição\n|2| Subtração\n|3| Multiplicação\n|4| Divisão\nDigite a opção referente a operação que deseja:"))
        numero2= float(input("Digite o segundo número:"))
        
#Valida qual operação será feita
        if operacao == 1:
            resultado = numero1 + numero2
        elif operacao == 2:
            resultado = numero1 - numero2
        elif operacao == 3:
            resultado = numero1 * numero2
            
            #Obriga o usuário a digitar um número diferente de 0 para o programa não fechar
        elif operacao == 4:
            if numero2 == 0:
                while numero2 == 0:
                    
                  numero2 =  float(input("Não é possível dividir por 0. Digite outro número:"))
                
            resultado = numero1 / numero2
            
        print(f"Resultado = {resultado}")
        
        #Verifica se a variável resultado sofreu variação, caso não retorna ao menu para que o usuário possa realizar uma primeira operação
    elif opcao == 2:
        if resultado is None:
            print("Sem resultado anterior na memória, voltando ao menu...")
            time.sleep(2)
            continue
            
        operacao = int(input("|1| Adição\n|2| Subtração\n|3| Multiplicação\n|4| Divisão\nDigite a opção referente a operação que deseja:"))
        numero2= float(input("Digite o segundo número:"))
        
        if operacao == 1:
            resultado = resultado + numero2
        elif operacao == 2:
            resultado = resultado - numero2
        elif operacao == 3:
            resultado = resultado * numero2
        elif operacao == 4:
            if numero2 == 0:
                while numero2 == 0:
                    numero2 = int(input("Não é possível dividir por 0. Digite outro número:"))
                
            resultado = resultado / numero2
            
        print(f"Resultado = {resultado}")
        
    elif opcao == 3:
        time.sleep(2)
        print("Calculadora Fechada.")
        break
       