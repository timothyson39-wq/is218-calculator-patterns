import pytest

from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations


def test_calculate_command_returns_result_and_records_it():
    history: list[str] = []
    calculation = ArithmeticCalculation.create(5, 3, Operations.add)
    command = CalculateCommand(calculation, history, label="add 5 3")

    assert command.execute() == 8
    assert history == ["add 5 3 = 8"]


def test_failed_calculation_leaves_history_intact():
    history = ["add 5 3 = 8"]
    calculation = ArithmeticCalculation.create(6, 0, Operations.divide)
    command = CalculateCommand(calculation, history)

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        command.execute()

    assert history == ["add 5 3 = 8"]


def test_history_command_returns_entries_in_order_in_a_copy():
    history = ["add 5 3 = 8", "subtract 5 3 = 2"]
    command = HistoryCommand(history)

    entries = command.execute()
    assert entries == ["add 5 3 = 8", "subtract 5 3 = 2"]
    entries.clear()

    assert history == ["add 5 3 = 8", "subtract 5 3 = 2"]


def test_history_command_returns_an_empty_list_before_any_calculations():
    assert HistoryCommand([]).execute() == []
