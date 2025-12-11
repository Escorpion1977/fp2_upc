from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal, getcontext
from typing import Tuple
from enum import Enum, auto

getcontext().prec = 10

RMV = Decimal("1130.00")
ASIG_FAMILIAR_PORC = Decimal("0.10")
UIT = Decimal("5350.00")
ESSALUD_PORC = Decimal("0.09")
SCTR_PORC = Decimal("0.0123")

class PensionType(Enum):
    ONP = auto()
    AFP_PRIMA = auto()
    AFP_HABITAT = auto()
    AFP_PROFUTURO = auto()
    AFP_INTEGRA = auto()

class Area(Enum):
    ADMINISTRATIVA = auto()
    ALMACEN = auto()
    OTRA = auto()

@dataclass
class Employee:
    dni: str
    nombre: str
    area: Area
    sueldo_basico: Decimal
    tiene_hijos: bool
    pension: PensionType

    def asignacion_familiar(self) -> Decimal:
        return (RMV * ASIG_FAMILIAR_PORC).quantize(Decimal("0.01")) if self.tiene_hijos else Decimal("0.00")

@dataclass
class PayrollPeriod:
    anio: int
    mes: int

    def key(self) -> Tuple[int, int]:
        return (self.anio, self.mes)

@dataclass
class PayrollItem:
    empleado: Employee
    periodo: PayrollPeriod

    horas_125: Decimal = Decimal("0")
    horas_135: Decimal = Decimal("0")
    horas_200: Decimal = Decimal("0")
    dias_inasistencia: Decimal = Decimal("0")
    adelantos: Decimal = Decimal("0")

    ingreso_bruto: Decimal = Decimal("0")
    desc_pension: Decimal = Decimal("0")
    desc_quinta: Decimal = Decimal("0")
    desc_total: Decimal = Decimal("0")
    neto_a_pagar: Decimal = Decimal("0")

    essalud: Decimal = Decimal("0")
    sctr: Decimal = Decimal("0")

    def valor_dia(self) -> Decimal:
        return ((self.empleado.sueldo_basico + self.empleado.asignacion_familiar()) / Decimal("30")).quantize(Decimal("0.01"))

    def valor_hora(self) -> Decimal:
        return (self.valor_dia() / Decimal("8")).quantize(Decimal("0.01"))
