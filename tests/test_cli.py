import runpy

import pytest

from calculator.cli import main


def test_calculator_session(monkeypatch, capsys):
    answers = iter([
        "history",
        "",
        " ADD 5 3 ",
        "subtract 1.5 2.25",
        "multiply -2 3",
        "divide 6 3",
        "history",
        "exit",
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    main()

    assert capsys.readouterr().out.splitlines() == [
        "History is empty.",
        "8.0",
        "-0.75",
        "-6.0",
        "2.0",
        "add 5 3 = 8",
        "subtract 1.5 2.25 = -0.75",
        "multiply -2 3 = -6",
        "divide 6 3 = 2",
    ]


@pytest.mark.parametrize(
    "command,message",
    [
        ("square 3 4", "Unknown command"),
        ("add 1", "requires exactly two operands"),
        ("add 1 2 3", "requires exactly two operands"),
        ("add 1 wrong", "Operands must be numbers"),
        ("divide 6 0", "Cannot divide by zero"),
        ("history extra", "history takes no operands"),
        ("exit extra", "exit takes no operands"),
    ],
)
def test_invalid_command_reports_error_and_recovers(monkeypatch, capsys, command, message):
    answers = iter([command, "history", "add 1 2", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    main()

    error, history, result = capsys.readouterr().out.splitlines()
    assert error.startswith("Error:")
    assert message in error
    assert history == "History is empty."
    assert result == "3.0"


def test_cli_stops_on_eof(monkeypatch, capsys):
    def end_of_input(prompt):
        raise EOFError

    monkeypatch.setattr("builtins.input", end_of_input)

    main()

    assert capsys.readouterr().out == ""


def test_module_entry_point_starts_cli(monkeypatch, capsys):
    answers = iter(["add 2 3", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    runpy.run_module("calculator", run_name="__main__")

    assert capsys.readouterr().out.splitlines() == ["5.0"]
