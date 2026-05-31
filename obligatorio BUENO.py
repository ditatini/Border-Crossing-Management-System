from datetime import date
from os import system, sys, path
import pickle
system ("cls")


usuario_log = None

Lista_funcionarios = [{"nombre": "Mateo", "apellido": "Ferreira", "cedula": "54595142", "fecha Nacimiento": date(2004,4,30), "fecha inicio del trabajo": date(2022,5,30), "contrasenia" : "jamon"} , 
{"nombre": "Juan", "apellido": "Pedro", "cedula": "54595143", "fecha nacimiento": date(2000,6,30), "fecha inicio del trabajo": date(2022,5,30), "contrasenia" : "queso"}, 
{"nombre": "Thiago", "apellido": "Pellegrino", "cedula": "56664777", "fecha Nacimiento": date(2004,7,7), "fecha inicio del trabajo": date(2022,5,30), "contrasenia" : "galapagos"}]

Lista_Pasajeros = [{"nombre": "Joao", "apellido": "Felix", "numdoc": "123", "Fecha Nacimiento": date(1999,3,24), "pais de nacimiento": "Brasil", "Vacuna Covid": True}, 
{"nombre": "Wilmar", "apellido": "Queen", "numdoc": "321", "fecha nacimiento": date(1995,8,23), "pais de nacimiento": "Nueva Zelanda", "Vacuna Covid": False},
{"nombre": "Stefan", "apellido": "Modric", "numdoc": "777", "fecha nacimiento": date(1995,8,23), "pais de nacimiento": "Croacia", "Vacuna Covid": True}]

Lista_ingresos = [{"funcionario": usuario_log ,"fecha de ingreso al pais": date(2022,5,25), "nombre" : "Joao","apellido": "Felix" ,"medio de transporte" : "particular", "origen" : "Sao Pablo", "Destino": "Durazno" },
{"funcionario": usuario_log ,"fecha de ingreso al pais": date(2021,2,4), "nombre" : "Wilmar", "apellido": "Queen" ,"medio de transporte" : "particular", "origen" : "Wellington", "Destino": "Montevideo" }]

lista_egresos = [{"funcionario": usuario_log, "fecha de egreso al pais": date(2022,6,9), "nombre" : "Joao", "apellido": "Felix", "medio de transporte": "particular", "origen actual" : "Durazno", "nuevo destino": "Pekín"},
{"funcionario": usuario_log, "fecha de egreso al pais": date(2021,7,10), "nombre" : "Stefan", "apellido": "Modric", "medio de transporte": "particular", "origen actual" : "Montevideo", "nuevo destino": "Taipéi" }]


#Menú Principal
def mostrar_menu ():
    print()
    print("             MENU           ")
    print("1 - Registrar nuevo funcionario de aduana")
    print("2 - Registrar nuevo pasajero")
    print("3 - Registrar nuevo ingreso al país")
    print("4 - Registrar nuevo egreso al país")
    print("5 - Cantidad de egresos por fecha")
    print("6 - Nacionalidades de los ingresados al país")
    print("7 - Flujo de ingresos y egresos a lo largo de un año")
    print()
    print ("0 - Para salir")
    

#Función de exclusividad de las opciones existentes
def seleccionar_opcion():
    opcion = input("Ingrese una opción: ")
    while opcion not in ["0","1","2","3","4","5","6","7"]:
        system("cls")
        print("--- Error --- ")
        print("La opción o caracter ingresado no es válido.")
        mostrar_menu()
        print()
        opcion = input("Por favor digíte una opción nuevamente: " )
    return opcion


#Función de logueo en el sistema
def login():
    usuario = input("¡Bienvenido! \nPor favor, ingrese su cédula sin puntos ni guiones: ")
    contrasenia = input("Ingrese su contraseña: ")
    usuario_logeado = None
    for usu in Lista_funcionarios:
        if usu ["cedula"]== usuario and usu["contrasenia"]== contrasenia:
            usuario_logeado = usu 
            break
    global usuario_log 
    usuario_log = usuario_logeado    
    return usuario_logeado


#Función de búsqueda de funcionarios
def buscar_funcionario(cedula):
    funcionario = None
    for func in Lista_funcionarios:
        if func ["cedula"] == cedula:
            funcionario =  func
            break

    return funcionario


#Función de registro de funcionarios
def registrar_funcionario():
    cedula = input("Ingrese su cédula sin puntos ni guiones: ")
    funcionario = buscar_funcionario(cedula)

    if funcionario == None :
        nombre = input("Ingrese su nombre: ")
        num_cedula = input("Nuevamente, ingrese su cédula sin puntos ni guiones: ")
        apellido = input("Ingrse su apellido: ")
        fecha_nacimiento = input("Ingrese su fecha de nacimiento de la forma --> dd/mm/aaaa : ")
        fecha_de_inicio_trabajo = input("Ingrese la fecha de inicio en la actividad laboral: ")
        contrasenia = input("Ingrese su contraseña: ")

        nuevo_funcionario = {"nombre": nombre, "cedula" : num_cedula, "apellido": apellido, "Fecha Nacimiento" : fecha_nacimiento, "fecha inicio del trabajo": fecha_de_inicio_trabajo, "contrasenia" : contrasenia}
        Lista_funcionarios.append(nuevo_funcionario)
        print("El funcionario se registró correctamente")

    else: 
        print("Ya existe un funcionario con esta cedula")


#Función de búsqueda de pasajeros
def buscar_pasajero(numdoc):
    pasajero = None
    for pasaj in Lista_Pasajeros:
        if pasaj ["numdoc"] == numdoc:
            pasajero = pasaj
            break
    return pasajero


#Función de registro de pasajeros
def registrar_pasajero():
    cedula = input("Ingrese su cedula sin puntos ni guiones: ")
    pasajero = buscar_pasajero(cedula)

    if pasajero == None :
        nombre = input("Ingrese su nombre: ")
        apellido = input("Ingrese su apellido: ")
        num_doc = input("Nuevamente, ingrese su número de documento sin puntos ni guiones: ")
        fecha_de_nacimiento = input("Ingrese su fecha de nacimiento de la forma --> dd/mm/aaaa : ")
        pais_de_nacimiento = input("Ingrese su país de nacimiento: ")
        vacuna_covid = str.upper(input("¿Cuenta usted con esquema de vacunación contra COVID-19? (Ingrese SI/NO): "))
        recibido = False
        if recibido == "SI":
            recibido = True
        nuevo_pasajero = {"nombre": nombre, "apellido": apellido, "numdoc": num_doc, "fecha nacimiento" : fecha_de_nacimiento, "pais de nacimiento" : pais_de_nacimiento, "vacuna covid" : vacuna_covid}
        Lista_Pasajeros.append (nuevo_pasajero)
        print("Se registró al pasajero correctamente")

    else: 
        print("Ya hay un registro con este número de documento")


#Función de reconocimiento de ingreso
def pasajero_ingreso (numdoc):
    existe_pasajero = False
    for pasajero in Lista_Pasajeros:
        if pasajero ["numdoc"] == numdoc:
            existe_pasajero = True
    return existe_pasajero


#Función de registro de ingreso
def registrar_ingreso ():
    numdoc = input("Ingrese el número de documuento del pasajero: ")
    pasajero_reconocido = pasajero_ingreso(numdoc)

    while pasajero_reconocido == False:
        print("Este pasajero no aparece en el registro")
        numdoc = input("Ingrese el número de documento del pasajero a registrar: ")
        pasajero_reconocido = pasajero_ingreso(numdoc)
    nombre_pasajero = input("Ingrese el nombre del pasajero: ")
    apellido_pasajero = input("Ingrese el apellido que figura en el documento: ")  
    fecha =  date.today() 
    medio_de_transporte = input("Mencione si vino en vehículo particular o colectivo: ")
    origen = input("Ingrese la ciudad de donde viene: ")
    destino = input("Ingrese la ciudad de destino: ")
    funcionario = usuario_log
    ingreso_nuevo = {"funcionario": funcionario, "nombre": nombre_pasajero, "apellido": apellido_pasajero, "fecha del ingreso al pais": fecha, "medio de transporte" : medio_de_transporte, "origen": origen, "destino": destino }
    Lista_ingresos.append(ingreso_nuevo)
    print("El ingreso se registró correctamente")


#Función de reconocimiento de egreso
def pasajero_egreso (numdoc):
    existe_pasajero = False
    for pasajero in Lista_Pasajeros:
        if pasajero ["numdoc"] == numdoc:
            existe_pasajero = True
    return existe_pasajero


#Función de registro de egreso
def registrar_egreso ():
    numdoc = input("Ingrese el número de documento del pasajero: ")
    pasajero_reconocido = pasajero_egreso(numdoc)
    while pasajero_reconocido == False:
        print("Este pasajero no figura como registrado")
        numdoc = input("Nuevamente, ingrese el número de documento del pasajero: ")
        pasajero_reconocido = pasajero_egreso(numdoc)
    nombre_pasajero = input("Ingrese el nombre del pasajero: ")
    apellido_pasajero = input("Ingrese el apellido que figura en el documento: ")
    fecha = date.today()
    medio_de_transporte = input("Mencione si vino en vehículo particular o colectivo: ")
    origen = input("Ingrese la ciudad de proveniencia: ")
    destino = input("Ingrese la ciudad de destino: ")
    funcionario = usuario_log
    egreso_nuevo = {"funcionario": funcionario, "nombre": nombre_pasajero, "apellido" : apellido_pasajero, "fecha de egreso al pais" : fecha, "medio de transporte" : medio_de_transporte, "origen": origen, "destino" : destino}
    lista_egresos.append(egreso_nuevo)
    print("El egreso se registró correctamete")


#Función de establecimiento de fecha
def seleccionar_fecha():
   dia = int(input("Ingrese el día: "))
   mes = int(input("Ingrese el mes: "))
   ano = int(input("Ingrese el año: "))

   fecha = date(ano,mes,dia)

   return fecha


#Función de egresos específicos
def egresos_determinadas_fechas():
    print("Ingrese una fecha de inicio para el conteo (debe ser previa a la que se le solicitará posteriormente): ", "\n")
    fecha_inicio =  seleccionar_fecha()
    print()
    print()
    print("Ingrese una fecha de cierre para el conteo de egresos: ", "\n")
    fecha_2 =  seleccionar_fecha()
    contador = 0   
    for egreso in lista_egresos:
        fecha_egreso = egreso ["fecha de egreso al pais"]
        if fecha_egreso > fecha_inicio and fecha_egreso < fecha_2:
            contador += 1
    print("La cantidad de egresos en estas fechas fue de", contador)

#Función de identificación de nacionalidad de los ingresos al país
def nacionalidad_ingresos():
    dic_countries = {}
    for ingreso in Lista_ingresos:
        country = ingreso["origen"]
        if country not in dic_countries:
            dic_countries[country] = 1
        else:
            dic_countries[country] += 1
    for country in dic_countries:
        print(f"Cantidad de ingresos provenientes de {country} : {dic_countries[country]} ingreso/s")

#Función de comparación de flujos (ingreso - egreso)
def comparacion_mes_ano():
    mes = int(input("Ingrese, númericamente, un mes: "))
    ano = int(input("Ingrese, númericamente, un año: "))
    contador_egreso_1 = 0
    contador_ingreso_1 = 0
    
    for egreso in lista_egresos:
    
        if egreso["fecha de egreso al pais"].month == mes and egreso["fecha de egreso al pais"].year == ano:
            contador_egreso_1 += 1
    
    for ingreso in Lista_ingresos:
        
        if ingreso["fecha de ingreso al pais"].month == mes and ingreso["fecha de ingreso al pais"].year == ano:
            contador_ingreso_1 += 1
            
    flujo_A = (contador_ingreso_1 + contador_egreso_1)

    mes2 = int(input("Ingrese, númericamente, un mes: "))
    ano2 = int(input("Ingrese, númericamente, un año: "))
    contador_egreso_2 = 0
    contador_ingreso_2 = 0
    
    for egreso in lista_egresos:
    
        if egreso["fecha de egreso al pais"].month == mes2 and egreso["fecha de egreso al pais"].year == ano2:
            contador_egreso_2 += 1
    
    for ingreso in Lista_ingresos:
        
        if ingreso["fecha de ingreso al pais"].month == mes2 and ingreso["fecha de ingreso al pais"].year == ano2:
            contador_ingreso_2 += 1
            
    flujo_B = (contador_ingreso_2 + contador_egreso_2)


    print ("La diferencia entre flujos es de: ", (flujo_B - flujo_A) )



#Variables para el funcionamiento del logueo y del menú
usuario = login()
while usuario == None: 
    print("El usuario no esta registrado, registrese")
    registrar_funcionario()
    usuario = login

#Función para cargar datos
def charge_data():
    global Lista_funcionarios, Lista_Pasajeros, Lista_ingresos, lista_egresos
    ruta_ejecucion = sys.path[0]
    nom_archivo = "datos.bin"
    ruta_completa = path.join(ruta_ejecucion, nom_archivo)
    if path.isfile(ruta_completa):
        salida = open(ruta_completa, "rb")
        data = pickle.load (salida)
        Lista_funcionarios = data[0]
        Lista_Pasajeros = data [1]
        Lista_ingresos = data [2]
        lista_egresos = data [3]
        salida.close()

#Función para guardar datos
def save_data():
    data = [Lista_funcionarios, Lista_Pasajeros, Lista_ingresos, lista_egresos]
    ruta_ejecucion = sys.path[0]
    nombre_archivo = "datos.bin"
    ruta_completa = path.join (ruta_ejecucion, nombre_archivo)
    salida = open(ruta_completa, "wb")
    pickle.dump (data, salida)
    salida.close()


mostrar_menu()


opcion = seleccionar_opcion()

#Cargar datos
charge_data()

while opcion != "0":
   
    if opcion == "1":
            system("cls")
            print("Registrar nuevo funcionario de aduana \n")
            print()
            registrar_funcionario()
            
    if opcion == "2":
            system("cls")
            print("Registrar nuevo pasajero \n")
            print()
            registrar_pasajero()
            
    if opcion == "3":
            system("cls")
            print("Registrar nuevo ingreso al país \n")
            print()
            registrar_ingreso()
            
    if opcion == "4": 
            system("cls")
            print("Registrar nuevo egreso al país \n")
            print()
            registrar_egreso()
            
    if opcion == "5":
            system("cls")
            print("Cantidad de egresos por fechas \n")
            print()
            egresos_determinadas_fechas()
            
    if opcion == "6":
            system("cls")
            print("Nacionalidades de los ingresados al país \n")
            print()
            nacionalidad_ingresos()
            
    if opcion == "7":
            system("cls")
            print("Flujo de ingresos y egresos a lo largo de un año \n")
            print()
            comparacion_mes_ano()
            
    
    #Guardar datos
    save_data()

    print()
    input("-Presione enter para continuar-")
    system("cls")
    print()
    mostrar_menu()
    print()
    opcion = seleccionar_opcion()

#Guardar datos
    save_data()
print()
print("Que tenga buen día, hasta la próxima")

