import json
import time

while True :
    users = input('Por favor ingresa tu nombre y apellido => ').strip()
    if not users.isalpha():
        print('Es obligatorio usar tu nombre intentalo de nuevo')

    else :
        print('-----------------------------------------------------------------------------')
        print(f'Sr {users} Bienvenido a nuestra plataforma para guardar usuarios localmente ')
        print('------------------------------------------------------------------------------')
        break

user_data = {}

while True :
        option = input("""
            -----------------------
                Menu de opciones
            -----------------------

            1.Guardar mombre
            2. Guardar edad
            3. GUardar ciudad
            4. Guardar escuela
            5. Salir
            ------------------------
            """)

        match option :
            case '1':
                userName = input('Ingresa tu nombre => ')
                user_data['name'] = userName
                print('Guardando nombre...')
                for u in range(5,0,-1):
                    print(f'Guardando....{u}')
                    time.sleep(1)
                print('Tu nombre ha sido guardado correctamente')
            case '2':
                userAge = int(input('Ingresa tu edad => '))
                user_data['age'] = userAge
                print('Guardando edad...')
                for u in range(5,0,-1):
                    print(f'Guardando....{u}')
                    time.sleep(1)
                print('Tu edad ha sido guardado correctamente')
            case '3':
                userCity = input('Ingresa tu ciudad => ')
                user_data['city'] = userCity
                print('Guardando ciudad...')
                for u in range(5,0,-1):
                    print(f'Guardando....{u}')
                    time.sleep(1)
                print('Tu ciudad ha sido guardado correctamente')
            case '4':
                userSchool = input('Ingresa tu escuela => ')
                user_data['school'] = userSchool
                print('Guardando escuela...')
                for u in range(5,0,-1):
                    print(f'Guardando....{u}')
                    time.sleep(1)
                print('Tu escuela ha sido guardado correctamente')
            case '5':
                print('Has elegido salir')
                for u in range(5,0,-1):
                    print(f'saliendo....{u}')
                    time.sleep(1)
                with open('user.json','w') as file_saved:
                    json.dump(user_data,file_saved,indent=4)
                print('Todos los datos han sido guardados correctamente ')
                break
            case _:
                print('Opcion no valida intentelo de nuevo \n')
