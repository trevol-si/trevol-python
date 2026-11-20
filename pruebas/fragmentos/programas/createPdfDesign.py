# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.pdf_designs.create_pdf_design(
    pdf_design_input={
        "template": "modern",
        "name": "Moderno verde",
        "accent_color": "#118305",
        "font": "inter",
        "logo": "company",
        "set_as_default": True,
    },
    # idempotency_key="VENTA-2026-000123",  # opcional: si falta, el SDK pone una y la repite en los reintentos
)
print(resultado)
