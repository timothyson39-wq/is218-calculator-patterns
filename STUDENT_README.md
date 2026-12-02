# My calculator submission

This terminal calculator supports addition, subtraction, multiplication, and division. It keeps a history of successful calculations for the current session.

## Setup, run, and test

Use Python 3.12 or newer. Run these commands from the repository root on WSL, Linux, or macOS.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m calculator
.venv/bin/python -m pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

## Example conversation

```text
> add 5 3
8.0
> divide 6 0
Error: Cannot divide by zero
> multiply -2 3
-6.0
> history
add 5 3 = 8
multiply -2 3 = -6
> exit
```

## Static, class, and instance methods

- `Operations.add(a, b)` is static because it only needs the two arguments.
- `Calculation.create(cls, a, b, operation)` is a class method. Calling it on `ArithmeticCalculation` makes `cls` refer to that class, so the factory creates an arithmetic calculation.
- `ArithmeticCalculation.execute(self)` is an instance method. It uses the numbers and operation stored in that calculation.

## Factory, Command, and Strategy

For `add 5 3`, the CLI reads the command, converts the operands to numbers, and picks `Operations.add` from its dictionary. That function is the **Strategy**. The **Factory** method `ArithmeticCalculation.create()` puts the numbers and the function in a calculation object. `CalculateCommand.execute()` runs the calculation, saves the successful result to history, and returns it for the CLI to print. `HistoryCommand` is a separate **Command** that returns a copy of the saved entries.

## OOP

- **Encapsulation** — The calculation keeps its operands and operation together. The history command returns a copy to protect the stored list from changes through that result.
- **Abstraction** — `Calculation` requires an `execute()` method. The command uses that method to get a result.
- **Inheritance** — `ArithmeticCalculation` inherits `create()` and provides a concrete `execute()` method.
- **Polymorphism** — `CalculateCommand` can run any `Calculation` implementation that follows the `execute()` contract.
- **Composition** — A command holds a calculation, and a calculation holds the operation it will call.

## SOLID

- **Single responsibility** — `Operations` handles arithmetic, the commands handle actions and history, and the CLI reads input and prints output.
- **Open/closed** — To add a two-operand operation such as remainder, add a static method and register its name in the CLI dictionary. The calculation and command can execute it through the same interfaces.
- **Liskov substitution** — Another `Calculation` can stand in for `ArithmeticCalculation` if its `execute()` returns a number or raises an appropriate error.
- **Interface segregation** — A calculation implementation is only required to implement `execute()`.
- **Dependency inversion** — `CalculateCommand` receives a `Calculation`, and the calculation receives its arithmetic function as an argument.

## Tests and GitHub Actions

The local suite passed 31 tests with 100% line coverage on Python 3.12. The tests cover the operations, the factory, history, the terminal entry point, error recovery, and end-of-input.

[Passing GitHub Actions run](https://github.com/timothyson39-wq/is218-calculator-patterns/actions/runs/46826217308)

## Coverage exclusions

The abstract `Calculation.execute()` declaration is excluded because it only defines the contract. The tests exercise the concrete `execute()` method.
