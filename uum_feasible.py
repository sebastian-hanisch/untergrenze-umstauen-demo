"""Lösbarkeit: Welcher Platz reicht immer (eigenes Modul, damit app.py nach einem Update keine neue Funktion aus einem schon geladenen Modul importieren muss)."""


def min_extra(stacks: int, layers: int) -> int:
    """Kleinster Platz, bei dem sich jede volle Bucht leeren lässt. Galle u. a. (arXiv 1703.04769, Annahme A1): Das geht immer, wenn für N Container
    N <= Stapel * H - (H - 1) gilt (H = Höchsthöhe). Mit N = Stapel * Lagen und H = Lagen + Platz heißt das (Stapel - 1) * Platz >= Lagen - 1."""
    return max(1, -(-(layers - 1) // (stacks - 1)))
