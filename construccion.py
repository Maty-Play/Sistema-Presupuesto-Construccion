import os
os.system("cls")

IVA = 0.19 
PRESUPUESTO_MAXIMO = 50000000

while True:
    nombre_proyecto = input("Ingrese el nombre del proyecto: ")
    try:
        cantida_metros_construir = int(input("Ingrese la cantidad de metros cuadrado a contruir: "))
        costo_por_metro = int(input("Ingrese el coste por metro cuadrado: "))
        cantidad_trabajadores = int(input("Ingrese la cantidad de trabajadores: "))
        pago = int(input("Ingrese el pago de los trabajadores: "))
        
        if cantida_metros_construir > 0 and costo_por_metro > 0 and cantidad_trabajadores > 0 and pago > 0:
            
            costo_materiales = cantida_metros_construir * costo_por_metro
            costo_mano_obra = cantidad_trabajadores * pago
            costo_neto = costo_materiales + costo_mano_obra
            iva_aplicado = costo_neto * IVA
            costo_total = costo_neto + iva_aplicado
            
            limite_ajustado = PRESUPUESTO_MAXIMO * 1.10
            
            if costo_total <= PRESUPUESTO_MAXIMO:
                
                estado = "Aprobado"
            elif costo_total > PRESUPUESTO_MAXIMO and  costo_total <= limite_ajustado:
                
                estado = "Presupuesto ajustado"
            else:
                
                estado = "Reprobado"
            
            costo_total_redondeado = round(costo_total,2)
            
            print("--------------------")
            print(f"Nombre del Proyecto: {nombre_proyecto}")
            print(f"Costo Total: ${costo_total_redondeado:.2f}")
            print(f"Estado del Proyecto: {estado}")
            print("--------------------")
        else:
            print("Todos los valores tienen que ser mayor a 0")
    except:
        print("¡ERROR! Deben ser numeros enteros, intentelo nuevamente")
