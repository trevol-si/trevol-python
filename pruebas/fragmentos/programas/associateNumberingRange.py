# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.numbering_ranges.associate_numbering_range(
    id="nrg_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    numbering_association_input={"remove_from_current_software": True},
    # idempotency_key="VENTA-2026-000123",  # opcional: si falta, el SDK pone una y la repite en los reintentos
)
print(resultado)
