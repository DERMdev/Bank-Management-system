import random
import os
import json

#clasesa para practicar las herecia de clases

class Persona(): 
    def __init__(self,nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):
    def __init__(self, nombre, apellido,cuenta,saldo, pin):
        super().__init__(nombre,apellido)
        self.cuenta = cuenta
        self.saldo = int(saldo)
        self.pin = pin

    def info(self):
        print('informacion del cliente'.upper().center(50,'*'))
        print(f'Nombre: {self.nombre.upper()} {self.apellido.upper()}')
        print(f'N° Cuenta: {self.cuenta}')
        print(f'Saldo: $ {self.saldo}')
        print(f'PIN: {self.pin}')

    def ingreso(self,abono):
        self.saldo += abono
        

    def retirar(self,retiro):
        if self.saldo >= retiro:
            self.saldo -= retiro
            return True
        return False
    
    def autenticar(self):
        intentos = 3
    
        while intentos > 0:
            print(f'TIENES {intentos} OPORTUNIDADES'.center(30,'*'))
        
            intento = input('introduce tu pin: ').strip()
            os.system('cls')
        
            if intento == self.pin:
                print('pin correcto'.upper().center(50,'-'))
                return True
        
            intentos -= 1
            print('pin incorrecto'.upper().center(50,'-'))
    
        os.system('cls')
        print('EXCEDISTE TUS INTENTOS, VUELTA EN 30 MIN'.center(50,'*'))
        return False

#funciones para tener acciones separadas en el programa, si algo sale mal tener mas demenusado el programa
def crear_pin():
    return f'{random.randint(1,999):03d}'

def crear_no_cuenta():
    return f'{random.randint(1,99999):05d}'

def crear_saldo():
    return random.randint(1000,20000)

def pedir_nombre():
    nombre = input('Nombre del cliente: '.upper())
    apellido = input('Apellido del cliente: '.upper())
    os.system('cls')
    return nombre , apellido

def bienvenida():
    print('bienvenidos al banco de jonia'.upper().center(50,'-'))

def abonar_dinero(cliente):
    print(f'saldo: ${cliente.saldo}'.upper())
    abono = int(input('Cuanto desea abonar: $'))
    os.system('cls')
    if abono % 100 == 0:
        cliente.ingreso(abono)
        print('transaccion hecha'.upper().center(50,'*'))
        print(f'Su saldo es $: {cliente.saldo}'.upper())
    else:
        print('introduzca un multiplo de 100')

def retirar_dinero(cliente):
        
    if cliente.saldo == 0:
        os.system('cls')
        print('Tienes 0 pesos'.upper())
        return

    print(f'saldo: ${cliente.saldo}'.upper())
    retiro = int(input('Cuanto desea retirar, solo multiplos de 100: $'))
    os.system('cls')
    if retiro % 100 ==0:
        if cliente.retirar(retiro):
            os.system('cls')
            print('transaccion hecha'.upper().center(50,'*'))
            print(f'Su saldo es $: {cliente.saldo}'.upper())
        else:
            print('FONDOS INSUFICIENTES'.center(50,'*'))
            print(f'PUEDES RETIRAR: ${cliente.saldo}')
    else:
        print('introduzca un multiplo de 100')

def pedir_cuenta():
    cuenta = input('introduce tu numero de cuentra:')
    os.system('cls')
    return cuenta

def buscar_cliente(clientes, numero_cuenta):
    for cliente in clientes:
        if cliente.cuenta == numero_cuenta:
            return cliente
    return None 

def guardar_clientes(clientes):
    datos = []

    for cliente in clientes:
        datos.append({
            'Nombre':cliente.nombre,
            'Apellido':cliente.apellido,
            'Cuenta': cliente.cuenta,
            'Saldo': cliente.saldo,
            'PIN': cliente.pin
        })

    with open('clientes.json','w') as archivo:
        json.dump(datos, archivo, indent=4)

def cargar_clientes():
    try:
        with open('clientes.json', 'r') as archivo:
            datos = json.load(archivo)

        clientes = []

        for c in datos:
            cliente = Cliente(
                c['Nombre'],
                c['Apellido'],
                c['Cuenta'],
                c['Saldo'],
                c['PIN']
            )
            clientes.append(cliente)
        
        return clientes
    
    except FileNotFoundError:
        return[]

def registrar_cliente(clientes):
    
    nombre, apellido = pedir_nombre()
    cuenta = crear_no_cuenta()
    saldo = crear_saldo()
    pin = crear_pin()

    cliente = Cliente(nombre, apellido, cuenta, saldo, pin)
    clientes.append(cliente)
    return cliente

def menu_1():
    clientes = cargar_clientes()    

    while True:
        print('''
        1...Login
        2...Registro
        3...Salir'''.upper())   
    
        opc = input('\neliga una opcion: '.upper())
        os.system('cls')
        match opc:
            case '1':
                print('login'.upper())
                numero_cuenta = pedir_cuenta()
                cliente = buscar_cliente(clientes,numero_cuenta)

                if cliente is None:
                    print('EL CLIENTE NO EXISTE'.center(50,'*'))
                    return

                if not cliente.autenticar():
                    print('ACCESO DENEGADO')
                    return
                
                menu_cliente(cliente,clientes)

            case '2':
                print('registrando cliente'.upper())
                nuevo_cliente = registrar_cliente(clientes)
                guardar_clientes(clientes)
                os.system('cls')
                print('cliente registrado'.upper().center(50,'*'))
                print(f'Numero de cuenta: {nuevo_cliente.cuenta}')
                print(f'PIN: {nuevo_cliente.pin}')
                print('Guarde estos datos para iniciar sesion.'.upper().center(50,'*'))
            case '3':
                print('tenga buen dia'.upper())
                break

def menu_cliente(cliente, clientes):
    

    while True:
        print('''
        1...Retirar
        2...abonar
        3...info
        4...salir'''.upper())
        
        opc = input('\neliga una opcion: '.upper())
        os.system('cls')
        match opc:
            case '1':
                retirar_dinero(cliente)
                guardar_clientes(clientes)
            case '2':
                abonar_dinero(cliente)
                guardar_clientes(clientes)
            case '3':
                cliente.info()
            case '4':
                print('tenga buen dia'.upper())
                break



def main():

    bienvenida()

    menu_1()




main()