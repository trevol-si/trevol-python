# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.paper_numbering_ranges.update_paper_numbering_range(
    id="pnr_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    paper_numbering_range_update={"valid_to": "2028-06-30"},
)
print(resultado)
