from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations


def main() -> None:
    operations = {
        "add": Operations.add,
        "subtract": Operations.subtract,
        "multiply": Operations.multiply,
        "divide": Operations.divide,
    }
    history: list[str] = []
    show_history = HistoryCommand(history)

    while True:
        try:
            words = input("> ").split()
        except EOFError:
            return

        if not words:
            continue

        name, *operands = words
        name = name.lower()
        if name in ("history", "exit"):
            if operands:
                print(f"Error: {name} takes no operands.")
                continue
            if name == "exit":
                return
            entries = show_history.execute()
            print("\n".join(entries) if entries else "History is empty.")
            continue

        if name not in operations:
            print(f"Error: Unknown command '{name}'.")
            continue
        if len(operands) != 2:
            print(f"Error: {name} requires exactly two operands.")
            continue

        try:
            a, b = map(float, operands)
        except ValueError:
            print("Error: Operands must be numbers.")
            continue

        # Select the operation, build a calculation, and let the command run it
        # and record its success before the CLI prints the result.
        calculation = ArithmeticCalculation.create(a, b, operations[name])
        label = " ".join([name, *operands])
        command = CalculateCommand(calculation, history, label=label)
        try:
            result = command.execute()
        except ValueError as error:
            print(f"Error: {error}")
            continue
        print(result)
