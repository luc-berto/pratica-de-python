def cadastrar_categorias():
    categorias = []

    while True:
        continuar = input("Deseja cadastrar uma categoria? (s/n): ").strip().lower()

        if continuar == "n":
            break
        elif continuar != "s":
            print("Letra inválida! Digite s ou n.")
            continue
        categoria = input("Digite o nome da categoria: ").strip().lower()
        if categoria == "":
            print("A categoria não pode ficar vazia!")
        elif categoria not in categorias:
            categorias.append(categoria)
        else:
            print("já inseriu esta categoria!")

    return categorias
def cadastrar_resultados(categorias):
    resultados = []
    
    while True:
        continuar = input("Deseja cadastrar outro resultado? (s/n): ").strip().lower()
       
        if continuar == "n":
            break
        elif continuar != "s":
            print("letra errada")
            continue
            
        real = input("Digte a categoria real: ").strip().lower()
        previsto = input("Digite a categopria prevista: ").strip().lower()

        if real in categorias and previsto in categorias:
            resultados.append({"real": real, "previsto": previsto})
        else:
            print("Categoria não cadastrada!")
            
                
    
    return resultados
def calcular_contadores(resultados,contadores):
    acerto = 0
    for categoria in contadores:
        contadores[categoria]["tp"] = 0
        contadores[categoria]["fp"] = 0
        contadores[categoria]["fn"] = 0
        contadores[categoria]["tn"] = 0
        for i in range(len(resultados)):
            if resultados[i]["previsto"] == categoria and resultados[i]["real"] == categoria:
                contadores[categoria]["tp"] += 1
                acerto+=1
            elif  resultados[i]["previsto"] == categoria and resultados[i]["real"] != categoria:
                contadores[categoria]["fp"] += 1
            elif resultados[i]["previsto"] != categoria and resultados[i]["real"] == categoria:
                contadores[categoria]["fn"] += 1
            elif resultados[i]["previsto"] != categoria and resultados[i]["real"] != categoria:
                contadores[categoria]["tn"] += 1
    return acerto


def calcular_metricas(contadores, metricas):
    for categoria in contadores:
        '''
                acuracy
        '''
        total = ( contadores[categoria]["tp"] +contadores[categoria]["fp"] + contadores[categoria]["fn"] + contadores[categoria]["tn"])
        if total ==0:
            metricas[categoria]["accuracy"] = 0
        else: 
            metricas[categoria]["accuracy"] = ((contadores[categoria]["tp"]+contadores[categoria]["tn"])/total*100)
        '''
         precision
        '''
    
        if(contadores[categoria]["tp"] + contadores[categoria]["fp"]) == 0:
            metricas[categoria]["precision"] = 0
        else:
            metricas[categoria]["precision"] = (contadores[categoria]["tp"] / (contadores[categoria]["tp"] + contadores[categoria]["fp"])) * 100
        '''
        recall
        '''
        if(contadores[categoria]["tp"] + contadores[categoria]["fn"]) == 0:
            metricas[categoria]["recall"] = 0
        else:
            metricas[categoria]["recall"] = contadores[categoria]["tp"] / (contadores[categoria]["tp"] + contadores[categoria]["fn"]) * 100 
        '''
        f1
        ''' 
        if(metricas[categoria]["precision"] + metricas[categoria]["recall"]) == 0:
            metricas[categoria]["f1"] = 0 
        else:
            metricas[categoria]["f1"] = 2 * (metricas[categoria]["precision"] * metricas[categoria]["recall"]) / (metricas[categoria]["precision"] + metricas[categoria]["recall"])
                          
def calcular_acuracy(resultados, contadores, metricas):   
    acerto = calcular_contadores(resultados, contadores)
        
    calcular_metricas(contadores, metricas)
    if len(resultados) == 0:
        return 0
    else:
        return (acerto / len(resultados)) * 100
    
def exibir_relatorio(metricas, matriz,acuracia_geral, macro_f1, weighted_f1, micro_f1):

    for categoria in metricas:
        print("Categoria:", categoria)
        print(f"Acurácia: {metricas[categoria]['accuracy']:.2f}%")
        print(f"Precision: {metricas[categoria]['precision']:.2f}%")
        print(f"Recall: {metricas[categoria]['recall']:.2f}%")
        print(f"F1-Score: {metricas[categoria]['f1']:.2f}%")
    print()
    print(f"Acurácia geral: {acuracia_geral:.2f}%")
    print(f"Macro F1: {macro_f1:.2f}%")
    print(f"Weighted F1: {weighted_f1:.2f}%")
    print(f"Micro F1: {micro_f1:.2f}%")
    print("Matriz de confusão:")
    print(f"{'Real / Previsto':<18}", end="")

    for categoria_prevista in matriz:
        print(f"{categoria_prevista:>12}", end="")

    print()

    # Valores da matriz
    for categoria_real in matriz:
        print(f"{categoria_real:<18}", end="")

        for categoria_prevista in matriz[categoria_real]:
            print(f"{matriz[categoria_real][categoria_prevista]:>12}", end="")

        print()

def calcular_matriz(resultados, matriz):

        for categoria in matriz:
            for categoria2 in matriz[categoria]:
                matriz[categoria][categoria2] = 0
        
        for i in range(len(resultados)):
           matriz[resultados[i]["real"]][resultados[i]["previsto"]] += 1

def calcular_f1(metricas):
    soma = 0
    for categoria in metricas:
        soma += metricas[categoria]["f1"]
    if not metricas:
        macro_f1 = 0
    else:
        macro_f1 = soma/len(metricas)
    return macro_f1

def calcular_media_pon(matriz, metricas):
    soma = 0
    peso1 = 0
    for categoria in matriz:
        peso = sum(matriz[categoria].values())
        soma+= metricas[categoria]["f1"] * peso
        peso1 += peso
    
    if(peso1 ==0):
        soma = 0
    else:
        soma = soma/peso1
    return soma

def calcular_microf1(contadores):
    total_tp = 0
    total_fp = 0
    total_fn = 0
    for categoria in contadores.keys():
        total_tp += contadores[categoria]["tp"]
        total_fp += contadores[categoria]["fp"]
        total_fn += contadores[categoria]["fn"]
    if(total_tp+total_fp == 0 or total_tp+total_fn == 0):
        precisao = 0
        recall = 0 
    else:
        precisao = total_tp/(total_tp+total_fp)
        recall = total_tp/(total_tp+total_fn)
    if( precisao+ recall == 0):
        f1_micro = 0
    else: 
        f1_micro = (2*precisao*recall)/(precisao+recall)
    return f1_micro *100

def inicializar_estruturas(categorias):
    contadores = {}
    for categoria in categorias:
        contadores[categoria] = {"tp": 0, "fp": 0, "fn": 0, "tn": 0}

    metricas = {}
    for categoria in categorias:
        metricas[categoria] = {
            "accuracy": 0,
            "precision": 0,
            "recall": 0,
            "f1": 0
        }

    matriz = {}
    for categoria in categorias:
        matriz[categoria] = {}
        for categoria2 in categorias:
            matriz[categoria][categoria2] = 0

    return contadores, metricas, matriz
def main():
    categorias = cadastrar_categorias()
    resultados = cadastrar_resultados(categorias)

    # Criação dos dicionários
    contadores, metricas, matriz = inicializar_estruturas(categorias)
    acuracia_geral = calcular_acuracy(resultados, contadores, metricas)
    calcular_matriz(resultados, matriz)
    macro_f1 = calcular_f1(metricas)
    weighted_f1 = calcular_media_pon(matriz, metricas)
    micro_f1 = calcular_microf1(contadores)
    
    
    exibir_relatorio(metricas, matriz,acuracia_geral, macro_f1, weighted_f1, micro_f1)  

if __name__ == "__main__":
    main()