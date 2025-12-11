from controller import PayrollController
from repository import PayrollRepository
from views import ConsoleView

def main():
    controller = PayrollController(PayrollRepository(), ConsoleView())
    controller.ejecutar()

if __name__ == "__main__":
    main()
