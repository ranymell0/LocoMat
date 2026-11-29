from datetime import date


def sobrepoe(inicio_a: date, fim_a: date, inicio_b: date, fim_b: date) -> bool:
    """RN04: dois períodos de dias (inclusivos) se sobrepõem se compartilham pelo menos um dia."""
    return inicio_a <= fim_b and inicio_b <= fim_a
