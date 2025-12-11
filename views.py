from decimal import Decimal

class ConsoleView:

    @staticmethod
    def menu():
        print("\n===== SISTEMA DE PLANILLAS (MVC / POO) =====")
        print("1. Registrar empleado")
        print("2. Registrar variables (horas extra, inasistencias, adelantos)")
        print("3. Calcular planilla del periodo")
        print("4. Ver boleta")
        print("5. Ver resumen planilla")
        print("0. Salir")

    @staticmethod
    def input_str(msg):
        return input(msg).strip()

    @staticmethod
    def input_int(msg):
        return int(input(msg).strip())

    @staticmethod
    def input_dec(msg):
        while True:
            try:
                return Decimal(input(msg).strip())
            except:
                print("❌ Número inválido")

    @staticmethod
    def pause():
        input("\nPresione ENTER para continuar...")
