from typing import Dict, Tuple, List
from models import Employee, PayrollItem, PayrollPeriod

class PayrollRepository:
    def __init__(self):
        self.empleados: Dict[str, Employee] = {}
        self.planillas: Dict[Tuple[str, Tuple[int, int]], PayrollItem] = {}

    def agregar_empleado(self, emp: Employee):
        self.empleados[emp.dni] = emp

    def obtener_empleado(self, dni: str):
        return self.empleados.get(dni)

    def listar_empleados(self):
        return list(self.empleados.values())

    def guardar_item(self, item: PayrollItem):
        self.planillas[(item.empleado.dni, item.periodo.key())] = item

    def obtener_item(self, dni: str, periodo: PayrollPeriod):
        return self.planillas.get((dni, periodo.key()))

    def listar_items_periodo(self, periodo: PayrollPeriod) -> List[PayrollItem]:
        return [
            it for (dni, per), it in self.planillas.items()
            if per == periodo.key()
        ]
