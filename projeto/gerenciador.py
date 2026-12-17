def adicionar_tarefa(tarefas, nome_tarefa):
    tarefa = {"tarefa": nome_tarefa, "completa": False}
    tarefas.append(tarefa)
    print(f"\nTarefa '{nome_tarefa}' foi adicionada com sucesso!")
    return 


def ver_tarefas(tarefas):
   print("\nLista de tarefas:")
   for indice, tarefa in enumerate(tarefas, start=1):
      status = "✓" if tarefa["completa"] else ""
      print(f"{indice }. [{status}] {tarefa['tarefa']} ")


def atualizar_nome_tarefa(tarefas, indice_tarefa, novo_nome_tarefa):
   indice_tarefa_ajustado = int(indice_tarefa) -1
   if indice_tarefa_ajustado >= 0 and indice_tarefa_ajustado < len(tarefas):  
    tarefas[indice_tarefa_ajustado]["tarefa"] = novo_nome_tarefa
    print(f"Tarefa {indice_tarefa} atualizada para {novo_nome_tarefa}.")
  
   else:
    print("Índice de tarefa inválido.")
   return

def completar_tarefa(tarefas, indice_tarefa):
   indice_tarefa_ajustado = int(indice_tarefa) - 1
   
   if indice_tarefa_ajustado >= 0 and indice_tarefa_ajustado < len(tarefas):
      tarefas[indice_tarefa_ajustado]["completa"] = True
      print(f"Tarefa {indice_tarefa} marcada como concluída.")
   
   else:
      print("Índice de tarefa inválido.")
   return

def deletar_tarefas_completadas(tarefas):
   for tarefa in tarefas[:]:
      if tarefa["completa"]:
         tarefas.remove(tarefa)
   print("\nDeletando tarefas completadas...")

   return

tarefas = []
while True:
    print("\nMenu do gerenciador de tarefas")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Atualizar tarefa")
    print("4 - Completar tarefa")
    print("5 - Deletar tarefa completadas")
    print("6 - Sair")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
     nome_tarefa = input("Digite o nome da tarefa: ")
     adicionar_tarefa(tarefas, nome_tarefa)

    elif escolha == "2":
       ver_tarefas(tarefas)

    elif escolha == "3":
       ver_tarefas(tarefas)
       indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ")
       novo_nome = input("\nDigite o novo nome da tarefa: ")
       atualizar_nome_tarefa(tarefas, indice_tarefa, novo_nome)

    elif escolha =="4":
     ver_tarefas(tarefas)
     indice_tarefa = input("Digite o número da tarefa que deseja completar: ")
     completar_tarefa(tarefas, indice_tarefa)

    elif escolha == "5":
        deletar_tarefas_completadas(tarefas)
        ver_tarefas(tarefas)
        
        
  
    elif escolha == "6":
        break

print("Saindo do gerenciador de tarefas...")