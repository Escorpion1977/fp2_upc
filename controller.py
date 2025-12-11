from models import Employee, Area, PensionType, PayrollItem, PayrollPeriod
from repository import PayrollRepository
from payroll_calculator import PayrollCalculator
from views import ConsoleView

class PayrollController:

    def __init__(self, repo: PayrollRepository, view: ConsoleView):
        self.repo = repo
        self.view = view

    def ejecutar(self):
        while True:
            self.view.menu()
            op = self.view.input_str("Opción: ")

            if op == "1": self.registrar_empleado()
            elif op == "2": self.registrar_variables()
            elif op == "3": self.calcular_planilla()
            elif op == "4": self.ver_boleta()
            elif op == "5": self.resumen()
            elif op == "0":
                print("Saliendo...")
                break

    def registrar_empleado(self):
        dni = self.view.input_str("DNI: ")
        nombre = self.view.input_str("Nombre: ")

        print("Áreas: 1) Administrativa 2) Almacén 3) Otra")
        area_op = self.view.input_int("Seleccione: ")
        area = [Area.ADMINISTRATIVA, Area.ALMACEN, Area.OTRA][area_op - 1]

        sueldo = self.view.input_dec("Sueldo básico: ")
        hijos = self.view.input_str("¿Tiene hijos? (s/n): ").lower() == "s"

        print("Pensión: 1) ONP 2) Prima 3) Hábitat 4) Profuturo 5) Integra")
        p = self.view.input_int("Seleccione: ")
        pension = list(PensionType)[p - 1]

        emp = Employee(dni, nombre, area, sueldo, hijos, pension)
        self.repo.agregar_empleado(emp)

        print("Empleado registrado.")
        self.view.pause()

    def registrar_variables(self):
        dni = self.view.input_str("DNI: ")
        emp = self.repo.obtener_empleado(dni)
        if not emp:
            print("No encontrado.")
            return

        anio = self.view.input_int("Año: ")
        mes = self.view.input_int("Mes: ")
        periodo = PayrollPeriod(anio, mes)

        item = self.repo.obtener_item(dni, periodo)
        if not item:
            item = PayrollItem(emp, periodo)

        item.horas_125 = self.view.input_dec("Horas 1.25x: ")
        item.horas_135 = self.view.input_dec("Horas 1.35x: ")
        item.horas_200 = self.view.input_dec("Horas 2.00x: ")
        item.dias_inasistencia = self.view.input_dec("Inasistencias: ")
        item.adelantos = self.view.input_dec("Adelantos: ")

        self.repo.guardar_item(item)
        print("Variables registradas.")
        self.view.pause()

    def calcular_planilla(self):
        anio = self.view.input_int("Año: ")
        mes = self.view.input_int("Mes: ")

        periodo = PayrollPeriod(anio, mes)
        items = self.repo.listar_items_periodo(periodo)

        if not items:
            print("No hay datos.")
            return

        for it in items:
            PayrollCalculator.calcular_totales(it)

        print("Planilla calculada.")
        self.view.pause()

    def ver_boleta(self):
        dni = self.view.input_str("DNI: ")
        anio = self.view.input_int("Año: ")
        mes = self.view.input_int("Mes: ")
        periodo = PayrollPeriod(anio, mes)

        item = self.repo.obtener_item(dni, periodo)
        if not item:
            print("Sin datos.")
            return

        PayrollCalculator.calcular_totales(item)

        print("\n==== BOLETA ====")
        print(f"{item.empleado.nombre} ({item.empleado.dni})")
        print(f"Ingreso Bruto: S/ {item.ingreso_bruto}")
        print(f"Pensión: S/ {item.desc_pension}")
        print(f"Renta 5ta: S/ {item.desc_quinta}")
        print(f"Adelantos: S/ {item.adelantos}")
        print(f"Neto: S/ {item.neto_a_pagar}")
        print(f"EsSalud: S/ {item.essalud}")
        print(f"SCTR: S/ {item.sctr}")
        self.view.pause()

    def resumen(self):
        anio = self.view.input_int("Año: ")
        mes = self.view.input_int("Mes: ")
        periodo = PayrollPeriod(anio, mes)

        items = self.repo.listar_items_periodo(periodo)
        if not items:
            print("Sin datos.")
            return

        print("\n=== RESUMEN PLANILLA ===")
        bruto = sum(it.ingreso_bruto for it in items)
        desc = sum(it.desc_total for it in items)
        neto = sum(it.neto_a_pagar for it in items)

        print(f"Bruto total: S/ {bruto}")
        print(f"Descuentos: S/ {desc}")
        print(f"Neto total: S/ {neto}")
        self.view.pause()
