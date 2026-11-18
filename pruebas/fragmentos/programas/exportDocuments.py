# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

archivo: bytes = trevol.reports.export_documents(
    format="csv",
    issued_from="2026-09-01",
    issued_to="2026-10-31",
)
# archivo son los bytes del CSV
