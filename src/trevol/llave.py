"""La llave de la API: su formato, su tipo y el entorno que se deduce de su prefijo (docs/api/43 §2.6.1 y docs/api/35).

Hay dos tipos de llave:
- `tvl_test_…` / `tvl_live_…`: la llave de UNA empresa (`key_type == "api"`).
- `tva_test_…` / `tva_live_…`: la llave de administración de una cuenta (`key_type == "account"`). En las rutas de una empresa va con
  `Trevol-Company` (el `com_…`) y `Trevol-Environment` (el de la llave), que pone el SDK.
"""

from __future__ import annotations

import re
from typing import Any, Literal

from .errores import ConfigurationError

Entorno = Literal["test", "live"]
TipoDeLlave = Literal["api", "account"]

_FORMATO = re.compile(r"(tvl|tva)_(test|live)_[0-9a-f]{64}")
_EMPRESA = re.compile(r"com_[0-9a-f]{32}")
_TIPO: dict[str, TipoDeLlave] = {"tvl": "api", "tva": "account"}


def analizar_llave(llave: Any) -> tuple[TipoDeLlave, Entorno]:
    """Valida la llave y devuelve su tipo (`api` o `account`) y su entorno: `test` (habilitación de la DIAN) o `live` (producción).
    El mensaje de error NUNCA incluye la llave."""
    m = _FORMATO.fullmatch(llave.strip()) if isinstance(llave, str) else None
    if not m:
        raise ConfigurationError(
            "La llave de la API no tiene el formato esperado (tvl_test_…, tvl_live_…, tva_test_… o tva_live_… con 64 caracteres "
            "hexadecimales). La de una empresa se crea en https://platform.trevol.si/llaves y la de administración en "
            "https://platform.trevol.si/administracion; pásala completa o define TREVOL_API_KEY."
        )
    return _TIPO[m.group(1)], m.group(2)  # type: ignore[return-value]


def entorno_de_la_llave(llave: Any) -> Entorno:
    """Valida la llave y devuelve su entorno (se conserva por compatibilidad: `analizar_llave` da además el tipo)."""
    return analizar_llave(llave)[1]


def validar_empresa(empresa: Any) -> str:
    """Valida el `com_…` de una empresa (`com_` y 32 caracteres hexadecimales en minúscula). El mensaje no repite el valor recibido:
    si por error pasaron la llave en lugar de la empresa, no debe terminar en un log."""
    if not isinstance(empresa, str) or not _EMPRESA.fullmatch(empresa.strip()):
        raise ConfigurationError(
            "company debe ser el id de una empresa de tu cuenta: com_ seguido de 32 caracteres hexadecimales en minúscula "
            "(lo ves en trevol.account.list_account_companies() o en la app)."
        )
    return empresa.strip()
