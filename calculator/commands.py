from calculator.calculation import Calculation


class CalculateCommand:
    def __init__(
        self,
        calculation: Calculation,
        history: list[str],
        label: str = "Calculation",
    ) -> None:
        self.calculation = calculation
        self.history = history
        self.label = label

    def execute(self) -> float:
        result = self.calculation.execute()
        self.history.append(f"{self.label} = {result:g}")
        return result


class HistoryCommand:
    def __init__(self, history: list[str]) -> None:
        self.history = history

    def execute(self) -> list[str]:
        return self.history.copy()
