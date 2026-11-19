"""Prueba de humo REAL en habilitación (docs/api/43 §2.10.4). NO es parte de la suite: la corre una persona, con una llave de PRUEBAS.

    TREVOL_API_KEY=tvl_test_… python pruebas/humo/humo.py
    TREVOL_API_KEY=tvl_test_… TREVOL_HUMO_ADMIN_KEY=tva_test_… python pruebas/humo/humo.py

Lecturas, un preview y un error tipado (validation_error); con TREVOL_HUMO_EMITIR=1 además EMITE una factura en habilitación, espera a
que quede final y descarga el PDF. Con TREVOL_HUMO_ADMIN_KEY además hace SOLO LECTURAS con una llave de administración de pruebas (la
llave, sus empresas y la empresa de una de ellas). Se NIEGA a correr si la llave no es tvl_test_ (y si TREVOL_HUMO_ADMIN_KEY no es
tva_test_). `TREVOL_BASE_URL` (opcional) apunta a otro servidor, p. ej. un Prism local.
"""

import base64
import hashlib
import hmac
import itertools
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

from trevol import ConfigurationError, NotFoundError, Trevol, ValidationError, Webhook

llave = os.environ.get("TREVOL_API_KEY", "")
if not re.fullmatch(r"tvl_test_[0-9a-f]{64}", llave):
    print("humo: me niego a correr si TREVOL_API_KEY no es una llave de PRUEBAS (tvl_test_…). Nunca se prueba con tvl_live_.", file=sys.stderr)
    sys.exit(2)

llave_admin = os.environ.get("TREVOL_HUMO_ADMIN_KEY", "")
if llave_admin and not re.fullmatch(r"tva_test_[0-9a-f]{64}", llave_admin):
    print("humo: me niego a usar TREVOL_HUMO_ADMIN_KEY si no es una llave de administración de PRUEBAS (tva_test_…).", file=sys.stderr)
    sys.exit(2)

servidor = {"base_url": os.environ["TREVOL_BASE_URL"]} if os.environ.get("TREVOL_BASE_URL") else {}
trevol = Trevol(llave, environment="test", **servidor)
pasos = []


def paso(nombre):
    def decorador(f):
        try:
            detalle = f()
            pasos.append((nombre, True))
            print(f"ok   {nombre}{' — ' + str(detalle) if detalle else ''}")
        except Exception as e:  # noqa: BLE001 - es una prueba de humo: cuenta cualquier fallo
            pasos.append((nombre, False))
            print(f"FALLA {nombre} — {e!r}")
        return f

    return decorador


@paso("get_health")
def _():
    trevol.general.get_health()


@paso("retrieve_company")
def _():
    c = trevol.general.retrieve_company()
    assert c.environment == "test", f"la empresa dice environment={c.environment}"
    return f"{c.name} ({c.nit})"


def factura_de_humo(externo, items=None):
    return {
        "external_id": externo, "customer": {"final_consumer": True},
        "items": items if items is not None else [
            {"description": "Prueba de humo del SDK de Trevol", "quantity": "1", "unit_price": "1000", "taxes": [{"code": "01", "rate": "19"}]}],
        "payment": {"form": "cash", "methods": [{"code": "10"}]}}


@paso("preview_invoice")
def _():
    p = trevol.invoices.preview_invoice(invoice_input=factura_de_humo("HUMO-PREVIEW"))
    return f"total {(p.totals or {}).get('total')}"


@paso("preview_invoice sin líneas → ValidationError (code validation_error)")
def _():
    try:
        trevol.invoices.preview_invoice(invoice_input=factura_de_humo("HUMO-INVALIDA", items=[]))
    except ValidationError as e:
        assert e.code == "validation_error", e.code
        return f"{e.status} {e.code} {e.errors[0].pointer if e.errors else ''}"
    raise AssertionError("no lanzó ValidationError")


@paso("list_invoices + paginate (3)")
def _():
    trevol.invoices.list_invoices(limit=3)
    n = len(list(itertools.islice(trevol.paginate(lambda c: trevol.invoices.list_invoices(limit=3, starting_after=c)), 3)))
    return f"{n} facturas"


@paso("retrieve_invoice inexistente → NotFoundError con request_id")
def _():
    try:
        trevol.invoices.retrieve_invoice(id="inv_" + "0" * 32)
    except NotFoundError as e:
        assert e.request_id and e.request_id.startswith("req_")
        return e.request_id
    raise AssertionError("no lanzó NotFoundError")


@paso("Webhook.verify (firmado ahora, con un secreto local)")
def _():
    clave = b"trevol-humo-secreto-de-32-bytes!"
    msg_id = "evt_" + "1" * 32
    cuerpo = json.dumps({"id": msg_id, "object": "event", "type": "webhook.test", "timestamp": datetime.now(timezone.utc).isoformat(),
                         "environment": "test", "api_version": "2026-10-22", "data": {}})
    ts = int(time.time())
    firma = "v1," + base64.b64encode(hmac.new(clave, f"{msg_id}.{ts}.{cuerpo}".encode(), hashlib.sha256).digest()).decode()
    e = Webhook("whsec_" + base64.b64encode(clave).decode()).verify(
        cuerpo, {"webhook-id": msg_id, "webhook-timestamp": str(ts), "webhook-signature": firma})
    return e.type


if os.environ.get("TREVOL_HUMO_EMITIR") == "1":
    creada = {}

    @paso("create_invoice (EMITE en habilitación)")
    def _():
        d = trevol.invoices.create_invoice(invoice_input=factura_de_humo(f"HUMO-PY-{int(time.time())}"))
        creada["id"] = d.id
        return f"{d.id} {d.status}"

    if creada:
        @paso("espera un estado final (hasta 90 s)")
        def _():
            limite = time.time() + 90
            while True:
                d = trevol.invoices.retrieve_invoice(id=creada["id"])
                if d.status not in ("pending", "sending", "processing"):
                    assert d.status == "accepted", f"status = {d.status}"
                    return d.status
                assert time.time() < limite, f"status = {d.status}"
                time.sleep(3)

        @paso("download_invoice_pdf")
        def _():
            pdf = trevol.invoices.download_invoice_pdf(id=creada["id"])
            assert bytes(pdf[:4]) == b"%PDF", "no es un PDF"
            return f"PDF {len(pdf)} bytes"
else:
    print("(no se emite nada: define TREVOL_HUMO_EMITIR=1 para emitir una factura en habilitación)")

if llave_admin:
    admin = Trevol(llave_admin, environment="test", **servidor)
    habilitada = {}

    @paso("account.retrieve_account (llave de administración)")
    def _():
        info = admin.account.retrieve_account()
        assert info.key.environment == "test", f"la llave dice environment={info.key.environment}"
        return f"{info.key.prefix} {','.join(info.key.permissions or [])}"

    @paso("account.list_account_companies + paginate (3)")
    def _():
        empresas = list(itertools.islice(admin.paginate(lambda c: admin.account.list_account_companies(limit=3, starting_after=c)), 3))
        for e in empresas:
            if e.status == "enabled":
                habilitada.setdefault("id", e.id)
        return f"{len(empresas)} empresas"

    @paso("una operación de empresa sin company → ConfigurationError sin llamar")
    def _():
        try:
            admin.general.retrieve_company()
        except ConfigurationError:
            return "ok"
        raise AssertionError("no lanzó ConfigurationError")

    if habilitada:
        @paso("with_company(…).general.retrieve_company (Trevol-Company y Trevol-Environment)")
        def _():
            c = admin.with_company(habilitada["id"]).general.retrieve_company()
            assert c.id == habilitada["id"], f"otra empresa: {c.id}"
            return f"{c.name} ({c.nit})"
    else:
        print("(la llave de administración no alcanza ninguna empresa habilitada: no se prueba with_company)")

fallas = [n for n, ok in pasos if not ok]
print(f"\n{len(pasos) - len(fallas)}/{len(pasos)} pasos bien")
sys.exit(1 if fallas else 0)
