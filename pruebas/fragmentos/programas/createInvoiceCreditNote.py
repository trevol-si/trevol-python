# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.invoices.create_invoice_credit_note(
    id="inv_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    invoice_credit_note_input={
        "external_id": "DEV-2026-000045",
        "lines": [{"line": 1, "quantity": "1"}],
        "description": "Una unidad llegó dañada",
    },
    # idempotency_key="VENTA-2026-000123",  # opcional: si falta, el SDK pone una y la repite en los reintentos
)
print(resultado)
