"""La llave de administración (tva_test_… / tva_live_…): formato, empresa, cabeceras, recurso `account` y que la llave no se filtre."""

import logging
import pickle

import pytest

import trevol
from conftest import CORTAR, DOCUMENTO, LLAVE_LIVE, LLAVE_TEST, json_, problema
from trevol import ConfigurationError, Trevol
from trevol._generado.tablas import OPERACIONES

TVA_TEST = "tva_test_" + "c4" * 32
TVA_LIVE = "tva_live_" + "d5" * 32
EMPRESA = "com_3f0c1a2b3f0c1a2b3f0c1a2b3f0c1a2b"
OTRA = "com_" + "9e" * 16
EMPRESA_CUENTA = {
    "id": EMPRESA, "object": "company", "nit": "900373427", "check_digit": "1", "name": "DISTRIBUIDORA LOS ANDES SAS", "trade_name": None,
    "status": "enabled", "onboarding": {"step": "done", "stop_reason": None}, "emission_environment": "live",
    "created_at": "2026-11-02T15:04:05Z", "enabled_at": "2026-11-03T10:00:00Z",
    "onboarding_url": "https://app.trevol.si/empresas/3f0c1a2b-3f0c-1a2b-3f0c-1a2b3f0c1a2b",
    "api_keys": {"active_test": 1, "active_live": 0},
}


def cabeceras_de_empresa(peticion):
    return {k: v for k, v in peticion["cabeceras"].items() if k in ("trevol-company", "trevol-environment")}


# ── La llave ────────────────────────────────────────────────────────────────
def test_tva_test_y_tva_live_dan_el_entorno_y_el_tipo_account():
    assert (Trevol(TVA_TEST).environment, Trevol(TVA_TEST).key_type) == ("test", "account")
    assert (Trevol(TVA_LIVE).environment, Trevol(TVA_LIVE).key_type) == ("live", "account")
    assert (Trevol(LLAVE_TEST).key_type, Trevol(LLAVE_LIVE).key_type) == ("api", "api")
    assert Trevol(LLAVE_TEST).company is None and Trevol(TVA_TEST).company is None


def test_tva_se_lee_de_trevol_api_key(monkeypatch):
    monkeypatch.setenv("TREVOL_API_KEY", TVA_LIVE)
    t = Trevol(company=EMPRESA)
    assert (t.key_type, t.environment, t.company) == ("account", "live", EMPRESA)


@pytest.mark.parametrize("mala", ["tva_test_abc", "tva_prod_" + "a1" * 32, "tva_test_" + "A1" * 32, "tva_test_" + "a1" * 33,
                                  "tvx_test_" + "a1" * 32, "tva_" + "a1" * 32, "TVA_TEST_" + "a1" * 32])
def test_una_tva_mal_formada_es_configurationerror_sin_la_llave_en_el_mensaje(mala):
    with pytest.raises(ConfigurationError) as info:
        Trevol(mala)
    assert mala not in str(info.value) and mala not in repr(info.value)
    assert "tva_test_…" in str(info.value) and "tvl_test_…" in str(info.value)


def test_environment_que_no_coincide_con_la_tva_es_error_antes_de_llamar():
    with pytest.raises(ConfigurationError, match="tva_test_ = habilitación"):
        Trevol(TVA_TEST, environment="live")
    with pytest.raises(ConfigurationError, match="tva_live_ = producción"):
        Trevol(TVA_LIVE, environment="test")
    assert Trevol(TVA_LIVE, environment="live").environment == "live"


def test_key_type_y_company_son_de_solo_lectura():
    t = Trevol(TVA_TEST, company=EMPRESA)
    with pytest.raises(AttributeError):
        t.key_type = "api"
    with pytest.raises(AttributeError):
        t.company = OTRA


# ── La empresa ──────────────────────────────────────────────────────────────
def test_company_con_una_tvl_es_configurationerror():
    with pytest.raises(ConfigurationError, match="solo aplica a una llave de administración"):
        Trevol(LLAVE_TEST, company=EMPRESA)
    with pytest.raises(ConfigurationError, match="una llave tvl_ ya es de una empresa"):
        Trevol(LLAVE_LIVE).with_company(EMPRESA)


@pytest.mark.parametrize("mala", ["com_123", "com_" + "AB" * 16, "com_" + "ab" * 17, "cus_" + "ab" * 16, "", 42, None, TVA_TEST, LLAVE_TEST])
def test_una_company_mal_formada_es_configurationerror_sin_repetir_el_valor(mala):
    if mala is not None:
        with pytest.raises(ConfigurationError) as info:
            Trevol(TVA_TEST, company=mala)
        if isinstance(mala, str) and mala:
            assert mala not in str(info.value)
    with pytest.raises(ConfigurationError) as info:
        Trevol(TVA_TEST).with_company(mala)
    if isinstance(mala, str) and mala:
        assert mala not in str(info.value)


def test_company_admite_espacios_alrededor():
    assert Trevol(TVA_TEST, company=f"  {EMPRESA}\n").company == EMPRESA


# ── Las cabeceras ───────────────────────────────────────────────────────────
@pytest.mark.parametrize("llave,entorno", [(TVA_TEST, "test"), (TVA_LIVE, "live")])
def test_tva_con_company_manda_trevol_company_y_trevol_environment_en_una_ruta_de_empresa(banco, llave, entorno):
    b = banco(json_(200, DOCUMENTO), llave=llave, company=EMPRESA)
    b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    p = b.peticiones[0]
    assert p["cabeceras"]["authorization"] == f"Bearer {llave}"
    assert cabeceras_de_empresa(p) == {"trevol-company": EMPRESA, "trevol-environment": entorno}


def test_tva_sin_company_en_una_ruta_de_empresa_es_configurationerror_y_no_sale_nada(banco):
    b = banco(json_(200, DOCUMENTO), llave=TVA_TEST)
    with pytest.raises(ConfigurationError, match=r"with_company") as info:
        b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    with pytest.raises(ConfigurationError):
        b.trevol.invoices.create_invoice(invoice_input={"external_id": "VENTA-1", "customer": {"final_consumer": True},
                                                        "items": [{"description": "Café", "quantity": "1", "unit_price": "1000"}]})
    assert b.peticiones == [] and TVA_TEST not in str(info.value)


def test_tva_en_account_y_en_health_no_manda_las_cabeceras_de_empresa(banco):
    b = banco(json_(200, {"status": "ok"}), llave=TVA_TEST, company=EMPRESA)
    b.trevol.account.retrieve_account()
    b.trevol.account.list_account_companies()
    b.trevol.general.get_health()
    assert [cabeceras_de_empresa(p) for p in b.peticiones] == [{}, {}, {}]
    assert [p["ruta"] for p in b.peticiones] == ["/v1/account", "/v1/account/companies", "/v1/health"]


def test_tva_sin_company_puede_llamar_account(banco):
    b = banco(json_(200, {"object": "list", "data": [], "has_more": False, "next_cursor": None}), llave=TVA_LIVE)
    b.trevol.account.list_account_requests()
    assert len(b.peticiones) == 1 and cabeceras_de_empresa(b.peticiones[0]) == {}


def test_tvl_nunca_manda_las_cabeceras_de_empresa_ni_aunque_vengan_en_headers(banco):
    b = banco(json_(200, DOCUMENTO))
    b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"], _headers={"Trevol-Company": EMPRESA, "trevol-environment": "live"})
    assert [cabeceras_de_empresa(p) for p in b.peticiones] == [{}, {}]


def test_con_tva_las_cabeceras_de_empresa_las_pone_el_sdk_aunque_vengan_otras_en_headers(banco):
    b = banco(json_(200, DOCUMENTO), llave=TVA_TEST, company=EMPRESA)
    b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"], _headers={"TREVOL-COMPANY": OTRA, "Trevol-Environment": "live"})
    assert cabeceras_de_empresa(b.peticiones[0]) == {"trevol-company": EMPRESA, "trevol-environment": "test"}


def test_tvl_en_una_ruta_de_account_es_configurationerror_antes_de_llamar(banco):
    b = banco(json_(200, {}))
    with pytest.raises(ConfigurationError, match="llave de administración"):
        b.trevol.account.retrieve_account()
    with pytest.raises(ConfigurationError):
        b.trevol.account.create_account_company(account_company_input={"nit": "900373427"})
    assert b.peticiones == []


def _cabeceras_serializadas(t, o):
    _, _, cabeceras, _, _ = t._cliente.param_serialize(o["metodo"], o["ruta"], header_params={"Trevol-Company": OTRA})
    return {k.lower(): v for k, v in cabeceras.items() if k.lower() in ("trevol-company", "trevol-environment")}


def test_cada_operacion_de_la_tabla_cae_en_su_regla():
    """Las 159 operaciones, una por una: con una tva_ y empresa, las de empresa llevan las dos cabeceras y las demás ninguna; con una tva_
    sin empresa, las de empresa fallan antes de la red; con una tvl_, nunca hay cabeceras y las de account fallan antes de la red."""
    assert len(OPERACIONES) == 159
    assert {o["llave"] for o in OPERACIONES} == {"api_o_administracion", "administracion", "ninguna"}
    assert {o["operationId"] for o in OPERACIONES if o["llave"] == "ninguna"} == {"getHealth"}
    assert all(o["ruta"].startswith("/account") == (o["llave"] == "administracion") for o in OPERACIONES)
    con_empresa, sin_empresa, tvl = Trevol(TVA_LIVE, company=EMPRESA), Trevol(TVA_LIVE), Trevol(LLAVE_LIVE)
    for o in OPERACIONES:
        de_empresa = o["llave"] == "api_o_administracion"
        esperado = {"trevol-company": EMPRESA, "trevol-environment": "live"} if de_empresa else {}
        assert _cabeceras_serializadas(con_empresa, o) == esperado, o["operationId"]
        if de_empresa:
            with pytest.raises(ConfigurationError):
                _cabeceras_serializadas(sin_empresa, o)
        else:
            assert _cabeceras_serializadas(sin_empresa, o) == {}, o["operationId"]
        if o["llave"] == "administracion":
            with pytest.raises(ConfigurationError):
                _cabeceras_serializadas(tvl, o)
        else:
            assert _cabeceras_serializadas(tvl, o) == {}, o["operationId"]


# ── with_company ────────────────────────────────────────────────────────────
def test_with_company_comparte_conexiones_y_no_cambia_el_cliente_original(banco):
    b = banco(json_(200, DOCUMENTO), llave=TVA_LIVE, company=EMPRESA, api_version="2026-10-22")
    base = b.trevol
    otro = base.with_company(OTRA)
    assert otro is not base and isinstance(otro, Trevol)
    assert (otro.company, base.company) == (OTRA, EMPRESA)
    assert (otro.key_type, otro.environment, otro.api_version) == ("account", "live", "2026-10-22")
    assert otro._cliente.rest_client is base._cliente.rest_client and otro._cliente.configuration is base._cliente.configuration
    otro.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    base.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    base.with_company(OTRA).with_company(EMPRESA).credit_notes.retrieve_credit_note(id="cn_" + "0" * 32)
    assert [cabeceras_de_empresa(p)["trevol-company"] for p in b.peticiones] == [OTRA, EMPRESA, EMPRESA]
    assert {p["cabeceras"]["trevol-version"] for p in b.peticiones} == {"2026-10-22"}


def test_with_company_desde_un_cliente_sin_company(banco):
    b = banco(json_(200, DOCUMENTO), llave=TVA_TEST)
    t = b.trevol
    t.with_company(EMPRESA).invoices.retrieve_invoice(id=DOCUMENTO["id"])
    with pytest.raises(ConfigurationError):
        t.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    assert len(b.peticiones) == 1 and cabeceras_de_empresa(b.peticiones[0]) == {"trevol-company": EMPRESA, "trevol-environment": "test"}


def test_with_company_conserva_reintentos_e_idempotency_key(banco):
    b = banco(problema(503, "dian_unavailable", {"retryable": True}), json_(201, DOCUMENTO), llave=TVA_TEST)
    b.trevol.with_company(EMPRESA).invoices.create_invoice(
        invoice_input={"external_id": "VENTA-1", "customer": {"final_consumer": True},
                       "items": [{"description": "Café", "quantity": "1", "unit_price": "1000"}]})
    assert len(b.peticiones) == 2 and len(b.esperas) == 1
    claves = {p["cabeceras"]["idempotency-key"] for p in b.peticiones}
    assert len(claves) == 1 and all(cabeceras_de_empresa(p)["trevol-company"] == EMPRESA for p in b.peticiones)


# ── El recurso account ──────────────────────────────────────────────────────
def test_retrieve_account_devuelve_el_modelo(banco):
    info = {"object": "account_key_info", "account": {"id": "acct_" + "1a" * 16},
            "key": {"id": "akey_" + "2b" * 16, "object": "account_key", "prefix": "tva_live_ab12c", "environment": "live",
                    "permissions": ["companies:read", "documents:read"], "allowed_ips": [], "api_version": "2026-11-18",
                    "scope": {"type": "all", "companies": []}}}
    b = banco(json_(200, info), llave=TVA_LIVE)
    r = b.trevol.account.retrieve_account()
    assert isinstance(r, trevol.AccountKeyInfo) and r.key.prefix == "tva_live_ab12c" and r.key.scope.type == "all"


def test_paginate_recorre_las_empresas_de_la_cuenta(banco):
    otra = {**EMPRESA_CUENTA, "id": OTRA, "nit": "900373428", "check_digit": None}
    b = banco(json_(200, {"object": "list", "data": [EMPRESA_CUENTA], "has_more": True, "next_cursor": EMPRESA}),
              json_(200, {"object": "list", "data": [otra], "has_more": False, "next_cursor": None}), llave=TVA_TEST)
    t = b.trevol
    empresas = list(t.paginate(lambda c: t.account.list_account_companies(limit=1, status="enabled", starting_after=c)))
    assert [e.id for e in empresas] == [EMPRESA, OTRA] and isinstance(empresas[0], trevol.AccountCompany)
    assert empresas[0].check_digit == "1" and empresas[1].check_digit is None and empresas[0].api_keys.active_test == 1
    assert "starting_after" not in b.peticiones[0]["ruta"] and f"starting_after={EMPRESA}" in b.peticiones[1]["ruta"]
    assert all(p["ruta"].startswith("/v1/account/companies?") for p in b.peticiones)


@pytest.mark.parametrize("metodo,ruta,args,fila", [
    ("list_account_company_api_keys", f"/v1/account/companies/{EMPRESA}/api_keys", {"id": EMPRESA},
     {"id": "key_" + "3c" * 16, "object": "api_key", "company": EMPRESA, "name": "ERP", "environment": "test", "permissions": "read",
      "customers_read": False, "allowed_ips": [], "api_version": "2026-11-18", "prefix": "tvl_test_9f8e7", "status": "active",
      "created_at": "2026-11-02T15:04:05Z", "last_used_at": None, "revoked_at": None, "created_via": "account_key"}),
    ("list_account_dian_documents", "/v1/account/dian_documents", {"direction": "received"}, {"id": "ddoc_" + "4d" * 16}),
    ("list_account_radian_events", "/v1/account/radian_events", {"code": "030"}, {"id": "rev_" + "5e" * 16}),
    ("list_account_requests", "/v1/account/requests", {"status": 404},
     {"object": "request", "id": "req_" + "6f" * 12, "method": "GET", "path": "/v1/invoices/{id}", "status": 404, "code": "not_found",
      "duration_ms": 12, "company": EMPRESA, "ip": "203.0.113.7", "idempotent_replayed": False, "created_at": "2026-11-02T15:04:05Z"}),
])
def test_paginate_con_cada_lista_de_account(banco, metodo, ruta, args, fila):
    segunda = {**fila, "id": fila["id"][:-2] + "00"}
    b = banco(json_(200, {"object": "list", "data": [fila], "has_more": True, "next_cursor": fila["id"]}),
              json_(200, {"object": "list", "data": [segunda], "has_more": False, "next_cursor": None}), llave=TVA_TEST)
    t = b.trevol
    ids = [x.id for x in t.paginate(lambda c: getattr(t.account, metodo)(limit=1, starting_after=c, **args))]
    assert ids == [fila["id"], segunda["id"]]
    assert [p["ruta"].split("?")[0] for p in b.peticiones] == [ruta, ruta]
    assert f"starting_after={fila['id']}" in b.peticiones[1]["ruta"]
    assert all(cabeceras_de_empresa(p) == {} for p in b.peticiones)


def test_create_account_company_pone_idempotency_key_y_la_repite_al_reintentar(banco):
    b = banco(problema(500, "internal_error", {"retryable": True}), json_(201, {**EMPRESA_CUENTA, "status": "pending"}), llave=TVA_LIVE)
    c = b.trevol.account.create_account_company(account_company_input={"nit": "900373427", "name": "DISTRIBUIDORA LOS ANDES SAS"})
    assert c.status == "pending" and len(b.peticiones) == 2
    assert b.peticiones[0]["metodo"] == "POST" and b.peticiones[0]["ruta"] == "/v1/account/companies"
    assert b.peticiones[0]["cabeceras"]["idempotency-key"] == b.peticiones[1]["cabeceras"]["idempotency-key"]
    assert '"nit": "900373427"' in b.peticiones[0]["cuerpo"] or '"nit":"900373427"' in b.peticiones[0]["cuerpo"]


def test_crear_una_llave_de_empresa_con_clave_propia_y_revocarla(banco):
    llave = {"id": "key_" + "3c" * 16, "object": "api_key", "company": EMPRESA, "name": "ERP", "environment": "test", "permissions": "write",
             "customers_read": False, "allowed_ips": [], "api_version": "2026-11-18", "prefix": "tvl_test_9f8e7", "status": "active",
             "created_at": "2026-11-02T15:04:05Z", "last_used_at": None, "revoked_at": None, "created_via": "account_key",
             "token": "tvl_test_" + "e7" * 32}
    b = banco(json_(201, llave), json_(200, {"id": llave["id"], "object": "api_key", "status": "revoked"}), llave=TVA_TEST)
    k = b.trevol.account.create_account_company_api_key(id=EMPRESA, account_api_key_input={"name": "ERP", "permissions": "write"},
                                                        idempotency_key="ALTA-LLAVE-ERP-1")
    r = b.trevol.account.revoke_account_company_api_key(id=EMPRESA, key_id=llave["id"])
    assert k.token == llave["token"] and r.status == "revoked"
    assert b.peticiones[0]["cabeceras"]["idempotency-key"] == "ALTA-LLAVE-ERP-1"
    assert (b.peticiones[1]["metodo"], b.peticiones[1]["ruta"]) == ("DELETE", f"/v1/account/companies/{EMPRESA}/api_keys/{llave['id']}")
    assert "idempotency-key" not in b.peticiones[1]["cabeceras"]


def test_create_account_company_api_key_no_se_reintenta_ante_un_5xx_ni_un_fallo_de_red(banco):
    # Al repetirla con la misma Idempotency-Key la API devuelve la llave con token null: un reintento a ciegas perdería el token.
    assert next(o["reintento"] for o in OPERACIONES if o["operationId"] == "createAccountCompanyApiKey") == "solo_429"
    entrada = {"name": "ERP", "permissions": "write"}
    a = banco(problema(503, "dian_unavailable", {"retryable": True}), llave=TVA_TEST)
    with pytest.raises(trevol.DianUnavailableError) as info:
        a.trevol.account.create_account_company_api_key(id=EMPRESA, account_api_key_input=entrada)
    assert len(a.peticiones) == 1 and a.esperas == [] and info.value.idempotency_key
    b = banco(CORTAR, llave=TVA_TEST)
    with pytest.raises(trevol.APIConnectionError):
        b.trevol.account.create_account_company_api_key(id=EMPRESA, account_api_key_input=entrada)
    assert len(b.peticiones) == 1
    c = banco(problema(429, "rate_limited", {"retryable": True, "limit": "api_keys"}, {"Retry-After": "2"}),
              json_(201, {"id": "key_" + "3c" * 16, "object": "api_key", "token": "tvl_test_" + "e7" * 32}), llave=TVA_TEST)
    k = c.trevol.account.create_account_company_api_key(id=EMPRESA, account_api_key_input=entrada)
    assert k.token.startswith("tvl_test_") and len(c.peticiones) == 2 and c.esperas == [2]
    assert c.peticiones[0]["cabeceras"]["idempotency-key"] == c.peticiones[1]["cabeceras"]["idempotency-key"]


def test_company_exists_es_conflicterror_con_la_empresa(banco):
    b = banco(problema(409, "company_exists", {"company": EMPRESA_CUENTA}), llave=TVA_LIVE)
    with pytest.raises(trevol.ConflictError) as info:
        b.trevol.account.create_account_company(account_company_input={"nit": "900373427"})
    assert info.value.code == "company_exists" and info.value.problem["company"]["id"] == EMPRESA


def test_key_limit_reached_es_conflicterror(banco):
    b = banco(problema(409, "key_limit_reached"), llave=TVA_TEST)
    with pytest.raises(trevol.ConflictError) as info:
        b.trevol.account.create_account_company_api_key(id=EMPRESA, account_api_key_input={"name": "ERP", "permissions": "read"})
    assert info.value.code == "key_limit_reached" and len(b.peticiones) == 1


def test_company_limit_reached_no_espera_una_hora_y_lanza_con_retry_after(banco):
    b = banco(problema(429, "company_limit_reached", {"retryable": True, "retry_after": 3600, "limit": "hour"},
                       {"Retry-After": "3600"}), llave=TVA_LIVE)
    with pytest.raises(trevol.RateLimitError) as info:
        b.trevol.account.create_account_company(account_company_input={"nit": "900373427"})
    assert info.value.retry_after == 3600 and info.value.problem["limit"] == "hour"
    assert len(b.peticiones) == 1 and b.esperas == [] and info.value.idempotency_key


def test_environment_mismatch_llega_como_permissiondeniederror(banco):
    b = banco(problema(403, "permission_denied", {"reason": "environment_mismatch"}), llave=TVA_TEST, company=EMPRESA)
    with pytest.raises(trevol.PermissionDeniedError) as info:
        b.trevol.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    assert info.value.problem["reason"] == "environment_mismatch"


# ── La llave nunca sale ─────────────────────────────────────────────────────
def test_la_llave_no_sale_en_repr_ni_en_errores_ni_en_logs(banco, caplog):
    caplog.set_level(logging.DEBUG)
    b = banco(problema(401, "invalid_api_key"), llave=TVA_LIVE, company=EMPRESA, max_retries=0)
    t = b.trevol
    with pytest.raises(trevol.AuthenticationError) as info:
        t.invoices.retrieve_invoice(id=DOCUMENTO["id"])
    e = info.value
    textos = [repr(t), str(t), repr(t.with_company(OTRA)), repr(t._cliente), repr(t._cliente._o), str(e), repr(e), str(e.problem),
              str(e.headers), caplog.text, repr(pickle.loads(pickle.dumps(e)))]
    secreto = TVA_LIVE[9:]
    assert not [x for x in textos if secreto in x]
    assert "key_type='account'" in repr(t) and EMPRESA in repr(t) and "environment='live'" in repr(t)
    with pytest.raises(ConfigurationError) as info2:
        Trevol(LLAVE_TEST).account.retrieve_account()
    assert LLAVE_TEST[9:] not in str(info2.value)
