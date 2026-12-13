from datetime import date

LIMITE_RESERVAS_ATIVAS_POR_PESSOA = 3  # M03: uma pessoa não bloqueia o estoque sozinha


def sobrepoe(inicio_a: date, fim_a: date, inicio_b: date, fim_b: date) -> bool:
    """RN04: dois períodos de dias (inclusivos) se sobrepõem se compartilham pelo menos um dia."""
    return inicio_a <= fim_b and inicio_b <= fim_a


def excedeu_limite_de_reservas(ativas_do_responsavel: int,
                               limite: int = LIMITE_RESERVAS_ATIVAS_POR_PESSOA) -> bool:
    """M03: True quando o responsável já atingiu o teto de reservas ativas."""
    return ativas_do_responsavel >= limite
