from decimal import Decimal
from models import PayrollItem, UIT, ESSALUD_PORC, SCTR_PORC, Area
from pension_strategy import PensionStrategy

class PayrollCalculator:

    @staticmethod
    def calcular_ingreso_bruto(item: PayrollItem) -> Decimal:
        emp = item.empleado
        valor_hora = item.valor_hora()

        extra_125 = valor_hora * item.horas_125 * Decimal("1.25")
        extra_135 = valor_hora * item.horas_135 * Decimal("1.35")
        extra_200 = valor_hora * item.horas_200 * Decimal("2.00")

        desc_inasistencia = (item.valor_dia() + (item.valor_dia() / Decimal("30"))) * item.dias_inasistencia

        ingreso = emp.sueldo_basico + emp.asignacion_familiar() + extra_125 + extra_135 + extra_200 - desc_inasistencia
        item.ingreso_bruto = ingreso.quantize(Decimal("0.01"))
        return item.ingreso_bruto

    @staticmethod
    def _calculo_progresivo(renta_neta: Decimal) -> Decimal:
        tramos = [
            (Decimal("5"), Decimal("0.08")),
            (Decimal("20"), Decimal("0.14")),
            (Decimal("35"), Decimal("0.17")),
            (Decimal("45"), Decimal("0.20")),
            (Decimal("9999"), Decimal("0.30")),
        ]

        impuesto = Decimal("0.00")
        renta_uit = renta_neta / UIT
        anterior = Decimal("0")

        for limite, tasa in tramos:
            if renta_uit > limite:
                base = limite - anterior
            else:
                base = renta_uit - anterior
            impuesto += base * UIT * tasa
            anterior = limite
            if renta_uit <= limite:
                break

        return impuesto.quantize(Decimal("0.01"))

    @staticmethod
    def calcular_quinta(item: PayrollItem) -> Decimal:
        renta_proyectada = item.ingreso_bruto * Decimal("12")
        renta_neta = renta_proyectada - (UIT * Decimal("7"))

        if renta_neta <= 0:
            item.desc_quinta = Decimal("0.00")
            return Decimal("0.00")

        anual = PayrollCalculator._calculo_progresivo(renta_neta)
        item.desc_quinta = (anual / Decimal("12")).quantize(Decimal("0.01"))
        return item.desc_quinta

    @staticmethod
    def calcular_totales(item: PayrollItem) -> None:
        PayrollCalculator.calcular_ingreso_bruto(item)

        item.desc_pension = PensionStrategy.calcular_descuento(item.empleado, item.ingreso_bruto)

        PayrollCalculator.calcular_quinta(item)

        item.desc_total = (item.desc_pension + item.desc_quinta + item.adelantos).quantize(Decimal("0.01"))
        item.neto_a_pagar = (item.ingreso_bruto - item.desc_total).quantize(Decimal("0.01"))

        item.essalud = (item.ingreso_bruto * ESSALUD_PORC).quantize(Decimal("0.01"))
        item.sctr = (item.ingreso_bruto * SCTR_PORC).quantize(Decimal("0.01")) if item.empleado.area == Area.ALMACEN else Decimal("0.00")
