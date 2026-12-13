"""Responsáveis autorizados a retirar ou reservar material (RN06)."""


class AcessoNegado(ValueError):
    pass


class CadastroAcesso:
    """Lista de nomes autorizados; a identificação é só o nome normalizado (sem senha)."""

    def __init__(self, nomes: list[str] | set[str] | tuple[str, ...] | None = None):
        self._nomes = {self._normalizar(n) for n in (nomes or []) if self._normalizar(n)}

    @staticmethod
    def _normalizar(nome: str) -> str:
        return (nome or "").strip().casefold()

    def autorizado(self, responsavel: str | None) -> bool:
        return self._normalizar(responsavel or "") in self._nomes

    def exigir(self, responsavel: str | None) -> str:
        nome = (responsavel or "").strip()
        if not nome:
            raise AcessoNegado("Informe o responsável.")
        if not self.autorizado(nome):
            raise AcessoNegado(f"{nome} não está autorizado a retirar ou reservar material.")
        return nome

    def listar(self) -> list[str]:
        return sorted(self._nomes)

    def cadastrar(self, nome: str) -> str:
        normalizado = self._normalizar(nome)
        if not normalizado:
            raise AcessoNegado("Informe o nome do responsável.")
        self._nomes.add(normalizado)
        return normalizado
