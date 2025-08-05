import textwrap
from tabulate import tabulate


def normalizar(elemento):
    remplazos = (
        ("á", "a"),
        ("é", "e"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
    )
    for a, b in remplazos:
        elemento = elemento.replace(a, b).replace(a.upper(), b.upper())
    return elemento


def MenuInicial():
    print(" 1) Identificar elementos\n"
          " 2) Consultar caracteristicas y propiedades\n"
          " 3) Consultar historia\n"
          " 4) Comparar\n"
          " 5) Agregar o quitar\n"
          " 6) Salir")
    opcion = input("Introduzca una opción: ")
    while opcion not in ("1", "2", "3", "4", "5", "6"):
        print("\n")
        print("Opción inválida\n"
              " 1) Identificar elementos\n"
              " 2) Consultar caracteristicas y propiedades\n"
              " 3) Consultar historia\n"
              " 4) Comparar\n"
              " 5) Agregar o quitar\n"
              " 6) Salir")
        opcion = input("Introduzca una opción: ")
    print("\n")
    return int(opcion)


def Identificar():
    archivo_elementos = open("archivos/elementos.txt", "r", encoding="utf-8")
    archivo_numero_atomico = open("archivos/Preguntas/numero atomico.txt", "r")
    archivo_clasificacion = open("archivos/Preguntas/clasificacion.txt", "r", encoding="utf-8")
    archivo_grupo = open("archivos/Preguntas/grupo.txt", "r")
    archivo_periodo = open("archivos/Preguntas/periodo.txt", "r")
    archivo_peso_atomico = open("archivos/Preguntas/peso atomico.txt", "r")

    elementos = archivo_elementos.readlines()
    numero_atomico = archivo_numero_atomico.readlines()
    clasificacion = archivo_clasificacion.readlines()
    grupo = archivo_grupo.readlines()
    periodo = archivo_periodo.readlines()
    peso_atomico = archivo_peso_atomico.readlines()

    archivo_elementos.close()
    archivo_numero_atomico.close()
    archivo_clasificacion.close()
    archivo_grupo.close()
    archivo_periodo.close()
    archivo_peso_atomico.close()

    for i in range(len(elementos)):
        elementos[i] = elementos[i][:-1]
        numero_atomico[i] = numero_atomico[i][:-1]
        clasificacion[i] = clasificacion[i][:-1]
        grupo[i] = grupo[i][:-1]
        periodo[i] = periodo[i][:-1]
        peso_atomico[i] = peso_atomico[i][:-1]

    preguntas = ["el número átomico",
                 "la clasificación",
                 "el grupo",
                 "el periodo",
                 "el peso átomico (al entero más cercano)"]
    respuestas = []
    for i in range(len(preguntas)):
        respuesta = input("¿Conoce " + preguntas[i] + "?(s/n): ").strip().lower()
        while respuesta not in ("s", "n"):
            respuesta = input("¿Conoce " + preguntas[i] + "?(s/n): ").strip().lower()
        if respuesta == "s":
            respuestas.append(input("Introduzca " + preguntas[i] + ": ").strip().lower())
        else:
            respuestas.append("")

    print("\n")
    bandera = 0
    e = -1
    for i in range(len(numero_atomico)):
        if numero_atomico[i] == respuestas[0]:
            aciertos = 0
            if normalizar(respuestas[1]) == normalizar(clasificacion[i].lower()):
                aciertos += 1
            if respuestas[2] == grupo[i]:
                aciertos += 1
            if respuestas[3] == periodo[i]:
                aciertos += 1
            if respuestas[4] == str(round(float(peso_atomico[i]))):
                aciertos += 1
            if aciertos == 4:
                bandera = 1
                print("El elemento es", elementos[i])
            else:
                print("Es posible que el elemento sea", elementos[i],
                      "con un "+str((aciertos+1)/5*100)+"% de probabilidad")
                e = i
            break
    if bandera == 0:
        for i in range(len(elementos)):
            contador = 0
            if respuestas[0] == numero_atomico[i]:
                contador += 1
            if respuestas[1] == clasificacion[i].lower():
                contador += 1
            if respuestas[2] == grupo[i]:
                contador += 1
            if respuestas[3] == periodo[i]:
                contador += 1
            if respuestas[4] == str(round(float(peso_atomico[i]))):
                contador += 1
            if contador >= 3 and i != e:
                bandera += 1
                print("Es posible que el elemento sea", elementos[i],
                      "con una coincidencia del " + str(contador * 100 / 5) + "%")
        if bandera == 0 and e == -1:
            print("No se encontraron elementos")

    input("\nContinuar")


def Consultar():
    archivo_elementos = open("archivos/elementos.txt", "r", encoding="utf-8")
    archivo_simbolos = open("archivos/simbolo.txt", "r")
    archivo_numero_atomico = open("archivos/Preguntas/numero atomico.txt", "r")
    archivo_clasificacion = open("archivos/Preguntas/clasificacion.txt", "r", encoding="utf-8")
    archivo_grupo = open("archivos/Preguntas/grupo.txt", "r")
    archivo_periodo = open("archivos/Preguntas/periodo.txt", "r")
    archivo_peso_atomico = open("archivos/Preguntas/peso atomico.txt", "r")
    archivo_punto_fusion = open("archivos/punto de fusion.txt", "r")
    archivo_punto_ebullicion = open("archivos/punto de ebullicion.txt", "r")
    archivo_estado = open("archivos/estado.txt", "r", encoding="utf-8")
    archivo_densidad = open("archivos/densidad.txt", "r")
    archivo_oxidacion = open("archivos/oxidacion.txt", "r")
    archivo_potencial = open("archivos/potencial.txt", "r", encoding="utf-8")
    archivo_estado_basico = open("archivos/estado basico.txt", "r", encoding="utf-8")
    archivo_vida_media = open("archivos/vida media.txt", "r", encoding="utf-8")
    archivo_radio_atomico = open("archivos/radio atomico.txt", "r")
    archivo_configuracion_electronica = open("archivos/configuracion electronica.txt", "r")
    archivo_energia_ionizacion = open("archivos/energia de ionizacion.txt", "r")
    archivo_electronegatividad_pauling = open("archivos/electronegatividad pauling.txt", "r")
    archivo_electronegatividad_allred = open("archivos/electronegatividad allred.txt", "r")
    archivo_porcentaje_corteza = open("archivos/porcentaje en corteza terrestre.txt", "r")
    archivo_orden_corteza = open("archivos/orden masa corteza terrestre.txt", "r")
    archivo_dureza = open("archivos/dureza.txt", "r")

    elementos = archivo_elementos.readlines()
    simbolos = archivo_simbolos.readlines()
    numero_atomico = archivo_numero_atomico.readlines()
    clasificacion = archivo_clasificacion.readlines()
    grupo = archivo_grupo.readlines()
    periodo = archivo_periodo.readlines()
    peso_atomico = archivo_peso_atomico.readlines()
    punto_fusion = archivo_punto_fusion.readlines()
    punto_ebullicion = archivo_punto_ebullicion.readlines()
    estado = archivo_estado.readlines()
    densidad = archivo_densidad.readlines()
    oxidacion = archivo_oxidacion.readlines()
    potencial = archivo_potencial.readlines()
    estado_basico = archivo_estado_basico.readlines()
    vida_media = archivo_vida_media.readlines()
    radio_atomico = archivo_radio_atomico.readlines()
    configuracion_electronica = archivo_configuracion_electronica.readlines()
    energia_ionizacion = archivo_energia_ionizacion.readlines()
    electronegatividad_pauling = archivo_electronegatividad_pauling.readlines()
    electronegatividad_allred = archivo_electronegatividad_allred.readlines()
    porcentaje_corteza = archivo_porcentaje_corteza.readlines()
    orden_corteza = archivo_orden_corteza.readlines()
    dureza = archivo_dureza.readlines()

    archivo_elementos.close()
    archivo_simbolos.close()
    archivo_numero_atomico.close()
    archivo_clasificacion.close()
    archivo_grupo.close()
    archivo_periodo.close()
    archivo_peso_atomico.close()
    archivo_punto_fusion.close()
    archivo_punto_ebullicion.close()
    archivo_estado.close()
    archivo_densidad.close()
    archivo_oxidacion.close()
    archivo_potencial.close()
    archivo_estado_basico.close()
    archivo_vida_media.close()
    archivo_radio_atomico.close()
    archivo_configuracion_electronica.close()
    archivo_energia_ionizacion.close()
    archivo_electronegatividad_pauling.close()
    archivo_electronegatividad_allred.close()
    archivo_porcentaje_corteza.close()
    archivo_orden_corteza.close()
    archivo_dureza.close()

    for i in range(len(elementos)):
        elementos[i] = elementos[i][:-1]
        simbolos[i] = simbolos[i][:-1]
        numero_atomico[i] = numero_atomico[i][:-1]
        clasificacion[i] = clasificacion[i][:-1]
        grupo[i] = grupo[i][:-1]
        periodo[i] = periodo[i][:-1]
        peso_atomico[i] = peso_atomico[i][:-1]
        punto_fusion[i] = punto_fusion[i][:-1]
        punto_ebullicion[i] = punto_ebullicion[i][:-1]
        estado[i] = estado[i][:-1]
        densidad[i] = densidad[i][:-1]
        oxidacion[i] = oxidacion[i][:-1]
        potencial[i] = potencial[i][:-1]
        estado_basico[i] = estado_basico[i][:-1]
        vida_media[i] = vida_media[i][:-1]
        radio_atomico[i] = radio_atomico[i][:-1]
        configuracion_electronica[i] = configuracion_electronica[i][:-1]
        energia_ionizacion[i] = energia_ionizacion[i][:-1]
        electronegatividad_pauling[i] = electronegatividad_pauling[i][:-1]
        electronegatividad_allred[i] = electronegatividad_allred[i][:-1]
        porcentaje_corteza[i] = porcentaje_corteza[i][:-1]
        orden_corteza[i] = orden_corteza[i][:-1]
        dureza[i] = dureza[i][:-1]

    bandera = 0
    elemento = input("Ingrese el nombre del elemento a consultar: ").strip().lower()
    print("\n")
    for i in range(len(elementos)):
        if normalizar(elemento) == normalizar(elementos[i].lower()):
            bandera = 1
            print(elementos[i], "\n",
                  "Símbolo:", simbolos[i], "\n",
                  "Número átomico:", numero_atomico[i], "\n",
                  "Clasificación:", clasificacion[i], "\n",
                  "Grupo:", grupo[i], "\n",
                  "Periodo:", periodo[i], "\n",
                  "Peso átomico:", peso_atomico[i], "\n",
                  "Punto de fusión (°C):", punto_fusion[i], "\n",
                  "Punto de ebullición (°C):", punto_ebullicion[i], "\n",
                  "Estado de agregación a 20°C 1013.25 hPa:", estado[i], "\n",
                  "Densidad (g/ml):", densidad[i], "\n",
                  "Niveles de oxidación:", oxidacion[i], "\n",
                  "Potencial estándar:", potencial[i], "\n",
                  "Estado básico:", estado_basico[i], "\n",
                  "Vida media:", vida_media[i], "\n",
                  "Radio atómico (pm):", radio_atomico[i], "\n",
                  "Configuración electrónica:", configuracion_electronica[i], "\n",
                  "Energía de ionización (eV):", energia_ionizacion[i], "\n",
                  "Electronegatividad de Pauling:", electronegatividad_pauling[i], "\n",
                  "Electronegatividad de Allred-Rochow:", electronegatividad_allred[i], "\n",
                  "Porcentaje en peso en la corteza terrestre:", porcentaje_corteza[i], "\n",
                  "Orden por porcentaje en masa en la corteza terrestre:", orden_corteza[i], "\n",
                  "Dureza de Mohs:", dureza[i], "\n")
    if bandera == 0:
        print("Revise posibles faltas de ortografía")
    input("\nContinuar")


def Historia():
    archivo_elementos = open("archivos/elementos.txt", "r", encoding="utf-8")
    archivo_historias = open("archivos/historias.txt", "r", encoding="utf-8")

    elementos = archivo_elementos.readlines()
    historias = archivo_historias.readlines()

    for i in range(len(elementos)):
        elementos[i] = elementos[i][:-1]
        historias[i] = historias[i][:-1]

    archivo_elementos.close()
    archivo_historias.close()

    bandera = 0
    elemento = input("Ingrese el nombre del elemento a consultar: ").strip().lower()
    print("\n")
    for i in range(len(elementos)):
        if normalizar(elemento) == normalizar(elementos[i].lower()):
            bandera = 1
            print(elementos[i])
            print(textwrap.fill(historias[i], width=80))
    if bandera == 0:
        print("Revise los acentos y posibles faltas de ortografía")
    input("\nContinuar")


def AgregarEliminar():
    archivo_elementos = open("archivos/elementos.txt", "r", encoding="utf-8")
    archivo_simbolos = open("archivos/simbolo.txt", "r")
    archivo_numero_atomico = open("archivos/Preguntas/numero atomico.txt", "r")
    archivo_clasificacion = open("archivos/Preguntas/clasificacion.txt", "r", encoding="utf-8")
    archivo_grupo = open("archivos/Preguntas/grupo.txt", "r")
    archivo_periodo = open("archivos/Preguntas/periodo.txt", "r")
    archivo_peso_atomico = open("archivos/Preguntas/peso atomico.txt", "r")
    archivo_punto_fusion = open("archivos/punto de fusion.txt", "r")
    archivo_punto_ebullicion = open("archivos/punto de ebullicion.txt", "r")
    archivo_estado = open("archivos/estado.txt", "r", encoding="utf-8")
    archivo_densidad = open("archivos/densidad.txt", "r")
    archivo_oxidacion = open("archivos/oxidacion.txt", "r")
    archivo_potencial = open("archivos/potencial.txt", "r", encoding="utf-8")
    archivo_estado_basico = open("archivos/estado basico.txt", "r", encoding="utf-8")
    archivo_vida_media = open("archivos/vida media.txt", "r", encoding="utf-8")
    archivo_radio_atomico = open("archivos/radio atomico.txt", "r")
    archivo_configuracion_electronica = open("archivos/configuracion electronica.txt", "r")
    archivo_energia_ionizacion = open("archivos/energia de ionizacion.txt", "r")
    archivo_electronegatividad_pauling = open("archivos/electronegatividad pauling.txt", "r")
    archivo_electronegatividad_allred = open("archivos/electronegatividad allred.txt", "r")
    archivo_porcentaje_corteza = open("archivos/porcentaje en corteza terrestre.txt", "r")
    archivo_orden_corteza = open("archivos/orden masa corteza terrestre.txt", "r")
    archivo_dureza = open("archivos/dureza.txt", "r")
    archivo_historias = open("archivos/historias.txt", "r", encoding="utf-8")

    elementos = archivo_elementos.readlines()
    simbolos = archivo_simbolos.readlines()
    numero_atomico = archivo_numero_atomico.readlines()
    clasificacion = archivo_clasificacion.readlines()
    grupo = archivo_grupo.readlines()
    periodo = archivo_periodo.readlines()
    peso_atomico = archivo_peso_atomico.readlines()
    punto_fusion = archivo_punto_fusion.readlines()
    punto_ebullicion = archivo_punto_ebullicion.readlines()
    estado = archivo_estado.readlines()
    densidad = archivo_densidad.readlines()
    oxidacion = archivo_oxidacion.readlines()
    potencial = archivo_potencial.readlines()
    estado_basico = archivo_estado_basico.readlines()
    vida_media = archivo_vida_media.readlines()
    radio_atomico = archivo_radio_atomico.readlines()
    configuracion_electronica = archivo_configuracion_electronica.readlines()
    energia_ionizacion = archivo_energia_ionizacion.readlines()
    electronegatividad_pauling = archivo_electronegatividad_pauling.readlines()
    electronegatividad_allred = archivo_electronegatividad_allred.readlines()
    porcentaje_corteza = archivo_porcentaje_corteza.readlines()
    orden_corteza = archivo_orden_corteza.readlines()
    dureza = archivo_dureza.readlines()
    historias = archivo_historias.readlines()

    archivo_elementos.close()
    archivo_simbolos.close()
    archivo_numero_atomico.close()
    archivo_clasificacion.close()
    archivo_grupo.close()
    archivo_periodo.close()
    archivo_peso_atomico.close()
    archivo_punto_fusion.close()
    archivo_punto_ebullicion.close()
    archivo_estado.close()
    archivo_densidad.close()
    archivo_oxidacion.close()
    archivo_potencial.close()
    archivo_estado_basico.close()
    archivo_vida_media.close()
    archivo_radio_atomico.close()
    archivo_configuracion_electronica.close()
    archivo_energia_ionizacion.close()
    archivo_electronegatividad_pauling.close()
    archivo_electronegatividad_allred.close()
    archivo_porcentaje_corteza.close()
    archivo_orden_corteza.close()
    archivo_dureza.close()
    archivo_historias.close()

    for i in range(len(elementos)):
        elementos[i] = elementos[i][:-1]
        simbolos[i] = simbolos[i][:-1]
        numero_atomico[i] = numero_atomico[i][:-1]
        clasificacion[i] = clasificacion[i][:-1]
        grupo[i] = grupo[i][:-1]
        periodo[i] = periodo[i][:-1]
        peso_atomico[i] = peso_atomico[i][:-1]
        punto_fusion[i] = punto_fusion[i][:-1]
        punto_ebullicion[i] = punto_ebullicion[i][:-1]
        estado[i] = estado[i][:-1]
        densidad[i] = densidad[i][:-1]
        oxidacion[i] = oxidacion[i][:-1]
        potencial[i] = potencial[i][:-1]
        estado_basico[i] = estado_basico[i][:-1]
        vida_media[i] = vida_media[i][:-1]
        radio_atomico[i] = radio_atomico[i][:-1]
        configuracion_electronica[i] = configuracion_electronica[i][:-1]
        energia_ionizacion[i] = energia_ionizacion[i][:-1]
        electronegatividad_pauling[i] = electronegatividad_pauling[i][:-1]
        electronegatividad_allred[i] = electronegatividad_allred[i][:-1]
        porcentaje_corteza[i] = porcentaje_corteza[i][:-1]
        orden_corteza[i] = orden_corteza[i][:-1]
        dureza[i] = dureza[i][:-1]
        historias[i] = historias[i][:-1]

    funcion = input(" 1) Agregar elementos\n"
                  " 2) Eliminar elementos\n"
                  "Ingrese la opción: ")
    while funcion not in ("1", "2"):
        funcion = input(" 1) Agregar elementos\n"
                        " 2) Eliminar elementos\n"
                        "Introduzca una opción correcta: ")

    print("\n")
    if funcion == "1":
        archivo_elementos = open("archivos/elementos.txt", "a", encoding="utf-8")
        archivo_simbolos = open("archivos/simbolo.txt", "a")
        archivo_numero_atomico = open("archivos/Preguntas/numero atomico.txt", "a")
        archivo_clasificacion = open("archivos/Preguntas/clasificacion.txt", "a", encoding="utf-8")
        archivo_grupo = open("archivos/Preguntas/grupo.txt", "a")
        archivo_periodo = open("archivos/Preguntas/periodo.txt", "a")
        archivo_peso_atomico = open("archivos/Preguntas/peso atomico.txt", "a")
        archivo_punto_fusion = open("archivos/punto de fusion.txt", "a")
        archivo_punto_ebullicion = open("archivos/punto de ebullicion.txt", "a")
        archivo_estado = open("archivos/estado.txt", "a", encoding="utf-8")
        archivo_densidad = open("archivos/densidad.txt", "a")
        archivo_oxidacion = open("archivos/oxidacion.txt", "a")
        archivo_potencial = open("archivos/potencial.txt", "a", encoding="utf-8")
        archivo_estado_basico = open("archivos/estado basico.txt", "a", encoding="utf-8")
        archivo_vida_media = open("archivos/vida media.txt", "a", encoding="utf-8")
        archivo_radio_atomico = open("archivos/radio atomico.txt", "a")
        archivo_configuracion_electronica = open("archivos/configuracion electronica.txt", "a")
        archivo_energia_ionizacion = open("archivos/energia de ionizacion.txt", "a")
        archivo_electronegatividad_pauling = open("archivos/electronegatividad pauling.txt", "a")
        archivo_electronegatividad_allred = open("archivos/electronegatividad allred.txt", "a")
        archivo_porcentaje_corteza = open("archivos/porcentaje en corteza terrestre.txt", "a")
        archivo_orden_corteza = open("archivos/orden masa corteza terrestre.txt", "a")
        archivo_dureza = open("archivos/dureza.txt", "a")
        archivo_historias = open("archivos/historias.txt", "a", encoding="utf-8")

        archivo_elementos.write(str(input("Introduzca el nombre del elemento: ").strip())+"\n")
        archivo_simbolos.write(str(input("Introduzca el símbolo del elemento: ").strip()) + "\n")
        archivo_numero_atomico.write(str(input("Introduzca el número átomico: ").strip()) + "\n")
        archivo_clasificacion.write(str(input("Introduzca la clasificación: ").strip()) + "\n")
        archivo_grupo.write(str(input("Introduzca el grupo: ").strip()) + "\n")
        archivo_periodo.write(str(input("Introduzca el periodo: ").strip()) + "\n")
        archivo_peso_atomico.write(str(input("Introduzca el peso átomico: ").strip()) + "\n")
        archivo_punto_fusion.write(str(input("Introduzca el punto de fusión: ").strip()) + "\n")
        archivo_punto_ebullicion.write(str(input("Introduzca el punto de ebullición: ").strip()) + "\n")
        archivo_estado.write(str(input("Introduzca el estado: ").strip()) + "\n")
        archivo_densidad.write(str(input("Introduzca la densidad: ").strip()) + "\n")
        archivo_oxidacion.write(str(input("Introduzca la oxidación: ").strip()) + "\n")
        archivo_potencial.write(str(input("Introduzca el potencial: ").strip()) + "\n")
        archivo_estado_basico.write(str(input("Introduzca el estado básico: ").strip()) + "\n")
        archivo_vida_media.write(str(input("Introduzca la vida media: ").strip()) + "\n")
        archivo_radio_atomico.write(str(input("Introduzca el radio átomico: ").strip()) + "\n")
        archivo_configuracion_electronica.write(str(input("Introduzca la configuracón electrónica: ").strip()) + "\n")
        archivo_energia_ionizacion.write(str(input("Introduzca la energía de ionización: ").strip()) + "\n")
        archivo_electronegatividad_pauling.write(str(input("Introduzca la electronegatividad de Pauling: ").strip()) + "\n")
        archivo_electronegatividad_allred.write(str(input("Introduzca la electronegatividad de Allred: ").strip()) + "\n")
        archivo_porcentaje_corteza.write(str(input("Introduzca el porcentaje de masa en la corteza terrestre: ").strip()) + "\n")
        archivo_orden_corteza.write(str(input("Introduzca el orden de masa: ").strip()) + "\n")
        archivo_dureza.write(str(input("Introduzca la dureza del elemento: ").strip()) + "\n")
        archivo_historias.write("Este elemento fue agregado manualmente" + "\n")

        archivo_elementos.close()
        archivo_simbolos.close()
        archivo_numero_atomico.close()
        archivo_clasificacion.close()
        archivo_grupo.close()
        archivo_periodo.close()
        archivo_peso_atomico.close()
        archivo_punto_fusion.close()
        archivo_punto_ebullicion.close()
        archivo_estado.close()
        archivo_densidad.close()
        archivo_oxidacion.close()
        archivo_potencial.close()
        archivo_estado_basico.close()
        archivo_vida_media.close()
        archivo_radio_atomico.close()
        archivo_configuracion_electronica.close()
        archivo_energia_ionizacion.close()
        archivo_electronegatividad_pauling.close()
        archivo_electronegatividad_allred.close()
        archivo_porcentaje_corteza.close()
        archivo_orden_corteza.close()
        archivo_dureza.close()
        archivo_historias.close()
        print("\n")
        print("Elemento agregado exitosamente")

    else:
        eli = input("Introduzca el nombre del elemento a eliminar: ").strip().lower()
        bandera = 0
        for i in range(len(elementos)):
            if normalizar(eli) == normalizar(elementos[i].lower()) and i > 117:
                elementos.pop(i)
                simbolos.pop(i)
                numero_atomico.pop(i)
                clasificacion.pop(i)
                grupo.pop(i)
                periodo.pop(i)
                peso_atomico.pop(i)
                punto_fusion.pop(i)
                punto_ebullicion.pop(i)
                estado.pop(i)
                densidad.pop(i)
                oxidacion.pop(i)
                potencial.pop(i)
                estado_basico.pop(i)
                vida_media.pop(i)
                radio_atomico.pop(i)
                configuracion_electronica.pop(i)
                energia_ionizacion.pop(i)
                electronegatividad_pauling.pop(i)
                electronegatividad_allred.pop(i)
                porcentaje_corteza.pop(i)
                orden_corteza.pop(i)
                dureza.pop(i)
                historias.pop(i)
                for x in range(len(elementos)):
                    elementos[x] = elementos[x]+"\n"
                    simbolos[x] = simbolos[x]+"\n"
                    numero_atomico[x] = numero_atomico[x]+"\n"
                    clasificacion[x] = clasificacion[x]+"\n"
                    grupo[x] = grupo[x]+"\n"
                    periodo[x] = periodo[x]+"\n"
                    peso_atomico[x] = peso_atomico[x]+"\n"
                    punto_fusion[x] = punto_fusion[x]+"\n"
                    punto_ebullicion[x] = punto_ebullicion[x]+"\n"
                    estado[x] = estado[x]+"\n"
                    densidad[x] = densidad[x]+"\n"
                    oxidacion[x] = oxidacion[x]+"\n"
                    potencial[x] = potencial[x]+"\n"
                    estado_basico[x] = estado_basico[x]+"\n"
                    vida_media[x] = vida_media[x]+"\n"
                    radio_atomico[x] = radio_atomico[x]+"\n"
                    configuracion_electronica[x] = configuracion_electronica[x]+"\n"
                    energia_ionizacion[x] = energia_ionizacion[x]+"\n"
                    electronegatividad_pauling[x] = electronegatividad_pauling[x]+"\n"
                    electronegatividad_allred[x] = electronegatividad_allred[x]+"\n"
                    porcentaje_corteza[x] = porcentaje_corteza[x]+"\n"
                    orden_corteza[x] = orden_corteza[x]+"\n"
                    dureza[x] = dureza[x]+"\n"
                    historias[x] = historias[x] + "\n"

                archivo_elementos = open("archivos/elementos.txt", "w", encoding="utf-8")
                archivo_simbolos = open("archivos/simbolo.txt", "w")
                archivo_numero_atomico = open("archivos/Preguntas/numero atomico.txt", "w")
                archivo_clasificacion = open("archivos/Preguntas/clasificacion.txt", "w", encoding="utf-8")
                archivo_grupo = open("archivos/Preguntas/grupo.txt", "w")
                archivo_periodo = open("archivos/Preguntas/periodo.txt", "w")
                archivo_peso_atomico = open("archivos/Preguntas/peso atomico.txt", "w")
                archivo_punto_fusion = open("archivos/punto de fusion.txt", "w")
                archivo_punto_ebullicion = open("archivos/punto de ebullicion.txt", "w")
                archivo_estado = open("archivos/estado.txt", "w", encoding="utf-8")
                archivo_densidad = open("archivos/densidad.txt", "w")
                archivo_oxidacion = open("archivos/oxidacion.txt", "w")
                archivo_potencial = open("archivos/potencial.txt", "w", encoding="utf-8")
                archivo_estado_basico = open("archivos/estado basico.txt", "w", encoding="utf-8")
                archivo_vida_media = open("archivos/vida media.txt", "w", encoding="utf-8")
                archivo_radio_atomico = open("archivos/radio atomico.txt", "w")
                archivo_configuracion_electronica = open("archivos/configuracion electronica.txt", "w")
                archivo_energia_ionizacion = open("archivos/energia de ionizacion.txt", "w")
                archivo_electronegatividad_pauling = open("archivos/electronegatividad pauling.txt", "w")
                archivo_electronegatividad_allred = open("archivos/electronegatividad allred.txt", "w")
                archivo_porcentaje_corteza = open("archivos/porcentaje en corteza terrestre.txt", "w")
                archivo_orden_corteza = open("archivos/orden masa corteza terrestre.txt", "w")
                archivo_dureza = open("archivos/dureza.txt", "w")
                archivo_historias = open("archivos/historias.txt", "w", encoding="utf-8")

                archivo_elementos.writelines(elementos)
                archivo_simbolos.writelines(simbolos)
                archivo_numero_atomico.writelines(numero_atomico)
                archivo_clasificacion.writelines(clasificacion)
                archivo_grupo.writelines(grupo)
                archivo_periodo.writelines(periodo)
                archivo_peso_atomico.writelines(peso_atomico)
                archivo_punto_fusion.writelines(punto_fusion)
                archivo_punto_ebullicion.writelines(punto_ebullicion)
                archivo_estado.writelines(estado)
                archivo_densidad.writelines(densidad)
                archivo_oxidacion.writelines(oxidacion)
                archivo_potencial.writelines(potencial)
                archivo_estado_basico.writelines(estado_basico)
                archivo_vida_media.writelines(vida_media)
                archivo_radio_atomico.writelines(radio_atomico)
                archivo_configuracion_electronica.writelines(configuracion_electronica)
                archivo_energia_ionizacion.writelines(energia_ionizacion)
                archivo_electronegatividad_pauling.writelines(electronegatividad_pauling)
                archivo_electronegatividad_allred.writelines(electronegatividad_allred)
                archivo_porcentaje_corteza.writelines(porcentaje_corteza)
                archivo_orden_corteza.writelines(orden_corteza)
                archivo_dureza.writelines(dureza)
                archivo_historias.writelines(historias)

                archivo_elementos.close()
                archivo_simbolos.close()
                archivo_numero_atomico.close()
                archivo_clasificacion.close()
                archivo_grupo.close()
                archivo_periodo.close()
                archivo_peso_atomico.close()
                archivo_punto_fusion.close()
                archivo_punto_ebullicion.close()
                archivo_estado.close()
                archivo_densidad.close()
                archivo_oxidacion.close()
                archivo_potencial.close()
                archivo_estado_basico.close()
                archivo_vida_media.close()
                archivo_radio_atomico.close()
                archivo_configuracion_electronica.close()
                archivo_energia_ionizacion.close()
                archivo_electronegatividad_pauling.close()
                archivo_electronegatividad_allred.close()
                archivo_porcentaje_corteza.close()
                archivo_orden_corteza.close()
                archivo_dureza.close()
                archivo_historias.close()

                bandera = 1
                break
        print("\n")
        if bandera == 1:
            print("Elemento eliminado exitosamente")
        else:
            print("Elemento no encontrado o no eliminable, revise los acentos y posibles faltas de ortografía")

    input("\nContinuar")


def Obtener_propiedad(archivo, linea):

    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            for i, prop in enumerate(f):
                prop = prop.strip()
                if i + 1 == linea:
                    return prop
    except FileNotFoundError:
        print(f"El archivo '{archivo}' no existe.")

    return None


def Obtener_linea_elemento(elemento, archivo):
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            for i, linea in enumerate(f, start=1):
                if normalizar(elemento.lower()) in normalizar(linea.lower()):
                    return i
    except FileNotFoundError:
        print(f"El archivo '{archivo}' no existe.")

    return None


def Comparar_propiedades(elemento1, elemento2):
    archivo_elementos = "archivos/elementos.txt"
    linea1 = Obtener_linea_elemento(elemento1, archivo_elementos)
    linea2 = Obtener_linea_elemento(elemento2, archivo_elementos)

    if linea1 and linea2:
        headers = ['Propiedad', elemento1, elemento2]
        table_data = []

        archivos = {
            'Símbolos': 'archivos/simbolo.txt',
            'Número atómico': 'archivos/Preguntas/numero atomico.txt',
            'Clasificación': 'archivos/Preguntas/clasificacion.txt',
            'Grupo': 'archivos/Preguntas/grupo.txt',
            'Periodo': 'archivos/Preguntas/periodo.txt',
            'Peso atómico': 'archivos/Preguntas/peso atomico.txt',
            'Punto fusión': 'archivos/punto de fusion.txt',
            'Punto ebullicion': 'archivos/punto de ebullicion.txt',
            'Estado': 'archivos/estado.txt',
            'Densidad': 'archivos/densidad.txt',
            'Oxidación': 'archivos/oxidacion.txt',
            'Potencial': 'archivos/potencial.txt',
            'Estado básico': 'archivos/estado basico.txt',
            'Vida media': 'archivos/vida media.txt',
            'Radio atómico': 'archivos/radio atomico.txt',
            'Configuración electrónica': 'archivos/configuracion electronica.txt',
            'Energia ionización': 'archivos/energia de ionizacion.txt',
            'Electronegatividad pauling': 'archivos/electronegatividad pauling.txt',
            'Electronegatividad allred': 'archivos/electronegatividad allred.txt',
            'Porcentaje en corteza': 'archivos/porcentaje en corteza terrestre.txt',
            'Orden corteza': 'archivos/orden masa corteza terrestre.txt',
            'Dureza': 'archivos/dureza.txt'
        }

        for archivo, ruta in archivos.items():
            propiedad1 = Obtener_propiedad(ruta, linea1)
            propiedad2 = Obtener_propiedad(ruta, linea2)

            if propiedad1 and propiedad2:
                table_data.append([archivo, propiedad1, propiedad2])

        print(tabulate(table_data, headers=headers, tablefmt="grid"))
    else:
        print("No se encontraron los elementos especificados.")

    input("\nContinuar")


opcion = MenuInicial()

while opcion != 6:
    if opcion == 1:
        Identificar()
    elif opcion == 2:
        Consultar()
    elif opcion == 3:
        Historia()
    elif opcion == 4:
        elemento1 = input("Ingrese el primer elemento: ").strip()
        elemento2 = input("Ingrese el segundo elemento: ").strip()
        Comparar_propiedades(elemento1, elemento2)
    else:
        AgregarEliminar()
    opcion = MenuInicial()
opcion = input("Hasta luego :)")
