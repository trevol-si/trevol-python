# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.account.revoke_account_company_api_key(
    id="id_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
    key_id="id_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b",
)
print(resultado)
