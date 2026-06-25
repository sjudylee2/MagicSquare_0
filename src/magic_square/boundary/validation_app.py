"""PyQt6 4×4 magic square validation demo."""

from __future__ import annotations

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from magic_square.boundary.display import validate_grid
from magic_square.constants import GRID_SIZE

G1_ROWS = [
    ["16", "3", "2", "13"],
    ["5", "10", "", "8"],
    ["9", "6", "7", "12"],
    ["4", "15", "14", ""],
]


class ValidationWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Magic Square — 검증")
        self._cells: list[list[QLineEdit]] = []
        central = QWidget()
        layout = QVBoxLayout(central)
        grid_layout = QGridLayout()
        for r in range(GRID_SIZE):
            row: list[QLineEdit] = []
            for c in range(GRID_SIZE):
                cell = QLineEdit(G1_ROWS[r][c])
                cell.setMaxLength(2)
                cell.setFixedWidth(40)
                grid_layout.addWidget(cell, r, c)
                row.append(cell)
            self._cells.append(row)
        layout.addLayout(grid_layout)
        btn = QPushButton("검증")
        btn.clicked.connect(self._on_validate)
        layout.addWidget(btn)
        self._result = QLabel("결과가 여기 표시됩니다.")
        self._result.setWordWrap(True)
        layout.addWidget(self._result)
        self.setCentralWidget(central)

    def _read_rows(self) -> list[list[str]]:
        return [[self._cells[r][c].text() for c in range(GRID_SIZE)] for r in range(GRID_SIZE)]

    def _on_validate(self) -> None:
        self._result.setText(validate_grid(self._read_rows()))


def main() -> None:
    app = QApplication(sys.argv)
    window = ValidationWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
