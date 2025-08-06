from btree import BTree
from student import Student

def main():
    print('Gestión de Estudiantes con Árbol B')
    m = int(input('Ingrese el grado del Árbol B: '))
    btree = BTree(m)

    while True:
        print('\nMenu ejercicio arboles b:')
        print('1. Agregar un estudiante')
        print('2. Listar estudiantes')
        print('3. Salir')
        op = int(input('Elija una opción: '))

        if op == 1:
            clave = int(input('Ingrese la clave del estudiante: '))
            nombre = input('Ingrese el nombre del estudiante: ')
            edad = int(input('Ingrese la edad del estudiante: '))
            estudiante = Student(clave, nombre, edad)
            btree.insert(estudiante)
            print('Estudiante agregado con éxito.')
        elif op == 2:
            print('\nLista de estudiantes (ordenados por clave): ')
            btree.traverse_inorder()
        elif op == 3:
            print('Gracias por usar el programa.')
            break
        else:
            print('Opción no válida. Intente de nuevo.')

if __name__ == '__main__':
    main()