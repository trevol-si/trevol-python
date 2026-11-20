# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.pdf_designs.update_pdf_design(
    id="pdd_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    pdf_design_update={"accent_color": "#0a64a8", "expected_version": 1},
)
print(resultado)
