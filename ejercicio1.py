#diccionarios
peliculas = {
'': [],
'': [],
'': [],
'': [],
'': [],
'': []
}

cartelera = {
'': [],
'': [],
'': [],
'': [],
'': [],
'': []
}

def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Cupos por género
2. Búsqueda de películas por rango de precio
3. Actualizar precio de película
4. Agregar película
5. Eliminar película
6. Salir
=====================================""")
    
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opción a realizar: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Error: debe ingresar un número entero.")

#validaciones pelicula
def validar_codigo(valor):
    if len(valor.strip()) == 0:
        return False
    return True


def validar_titulo(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_genero(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_duracion_minima(valor):
    duracion_de_la_pelicula=int(valor)
    try:
        if valor>0:
            return True
        return False
    except:
        return False

def validar_clasificacion(valor):
    if valor.upper() in ("A", "B", "C"):
        return True
    return False

def validar_idioma(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_fomato(valor):
    if valor == "s":
        return True
    elif valor == "n":
        return True
    else:
        return False

#validaciones cartelera
def validar_precio(valor):
    try:
        precio = int(valor)
        if valor>0:
            return True
        return False
    except:
        return False
    
def validar_cupos(valor):
    try:
        cupos = int(valor)
        if valor>=0:
            return True
        return False
    except:
        return False

#acciones
def cupos_genero(genero,diccionario):
    contador=0
    for x in diccionario:
        if x[1] == genero:
            contador+=1
            for contador in cartelera:
                print(cartelera[1])
                return True
    return False


def busqueda_precio(p_min, p_max):
    pass

def buscar_codigo(codigo, peliculas):
    for k in peliculas:
        if k == codigo:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, cartelera):
    if buscar_codigo(codigo, cartelera):
        cartelera[codigo][1]=int(nuevo_precio)
        return True
    return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
    peliculas[codigo]=(titulo, genero, duracion, clasificacion, idioma, es_3d)
    cartelera[codigo]=(precio, cupos)

def eliminar_pelicula(codigo,diccionario):
    if buscar_codigo in diccionario:
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    else:
        return False



#menu
while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion == 1:
        genero=input("Ingrese género de la película: ")
    elif opcion == 2:
        precio_minimo=input("Ingrese el precio minimo: ")
        precio_maximo=input("Ingrese el precio maximo: ")
    elif opcion == 3:
        codigo_pelicula=input("Ingrese el código de la película: ").strip()
        nuevo_precio=input("Ingrese el nuevo precio de la película: ")
        if actualizar_precio(codigo_pelicula,nuevo_precio, cartelera):
            print( "Precio actualizado.")
        else:
            print("El código no existe")
        pass
    elif opcion == 4:
        while True:
            codigo_de_la_pelicula=input("Ingrese el código de la película: ")
            if validar_codigo(codigo_de_la_pelicula):
                break
            else:
                print("No puede ser un codigo ya existente ni tampoco estar en blanco.")
        while True:
            titulo_pelicula=input("Ingrese el titulo de la película: ")
            if validar_titulo(titulo_pelicula):
                break
            else:
                print("El titulo no puede estar vacio.")
        while True:
            genero_de_la_pelicula=input("Ingrese el género de la película: ")
            if validar_genero(genero_de_la_pelicula):
                break
            else:("el genero no puede estar vacio.")
        while True:
            try:
                duracion_de_la_pelicula=input("Ingrese la duración de la película: ")
                if validar_duracion_minima(int(duracion_de_la_pelicula)):
                    break
                else:
                    print("la duración debe ser mayor que 0.")
            except:
                print("debe ingresar un número entero.")
        while True:
            clasificacion_pelicula=input("ingrese la clasificación de la película: ")
            if validar_clasificacion(clasificacion_pelicula):
                break
            else:
                print("Debe ser una opciion entre 'A', 'B' o 'C'.")
        while True:
            idioma_de_la_pelicula=input("Ingrese el idioma de la película: ")
            if validar_idioma(idioma_de_la_pelicula):
                break
            else:
                print("El idioma no puede estar vacío. ")
        while True:
            formato_pelicula=input("¿Es 3D? (s/n)?: ")
            if validar_fomato(formato_pelicula):
                break
            else:
                print(" tiene que ser una opción entre 's' o 'n'.")
        while True:
            try:
                precio=input("Ingrese el precio de la película: ")
                if validar_precio(int(precio)):
                    break
                else:
                    print("el precio debe ser un entero mayor a 0.")
            except:
                print("Debe ingresar un número entero.")
        while True:
            try:
                cupos_pelicula=input("Ingrese la cantidad de cupos de la película: ")
                if validar_cupos(int(cupos_pelicula)):
                    break
                else:
                    print("debe ser mayor o igual a 0'.")
            except:
                print("debe ingresar un número entero.")
        agregar_pelicula(codigo_de_la_pelicula,titulo_pelicula, genero_de_la_pelicula,int(duracion_de_la_pelicula),clasificacion_pelicula, idioma_de_la_pelicula,formato_pelicula,int(precio),int(cupos_pelicula),peliculas,cartelera)
        print("Pelicula agregada correctamente.")
    elif opcion == 5:
        codigo_a_eliminar=input("Ingrese el codigo a eliminar: ")
        if eliminar_pelicula(codigo_a_eliminar,peliculas):
            print("Codigo eliminado.")
        else:
            print("El codigo no existe.")
    else:
        print("Programa finalizado.")
        break