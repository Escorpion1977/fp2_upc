from decimal import Decimal
from models import PensionType, Employee

class PensionStrategy:

    @staticmethod
    def calcular_descuento(empleado: Employee, base: Decimal) -> Decimal:
        if empleado.pension == PensionType.ONP:
            return (base * Decimal("0.13")).quantize(Decimal("0.01"))

        aporte_oblig = base * Decimal("0.10")
        prima_seguro = base * Decimal("0.0137")

        comisiones = {
            PensionType.AFP_PRIMA: Decimal("0.0160"),
            PensionType.AFP_HABITAT: Decimal("0.0147"),
            PensionType.AFP_PROFUTURO: Decimal("0.0169"),
            PensionType.AFP_INTEGRA: Decimal("0.0155"),
        }

        comision = base * comisiones.get(empleado.pension, Decimal("0.00"))
        total = aporte_oblig + prima_seguro + comision

        return total.quantize(Decimal("0.01"))
