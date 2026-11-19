# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.account.create_account_company_api_key(
    id="id_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    account_api_key_input={"name": "ERP de la bodega", "permissions": "write"},
    # idempotency_key="VENTA-2026-000123",  # opcional: si falta, el SDK pone una y la repite en los reintentos
)
print(resultado)
