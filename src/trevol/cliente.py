"""El cliente: `Trevol(api_key, ...)` (docs/api/43 §2.6.1)."""

from __future__ import annotations

import os
import platform
from typing import Any, Callable, Iterator, Optional

from trevol._generado.api.account_api import AccountApi
from trevol._generado.api.balance_api import BalanceApi
from trevol._generado.api.credit_notes_api import CreditNotesApi
from trevol._generado.api.debit_notes_api import DebitNotesApi
from trevol._generado.api.equivalent_document_adjustments_api import EquivalentDocumentAdjustmentsApi
from trevol._generado.api.equivalent_documents_api import EquivalentDocumentsApi
from trevol._generado.api.events_api import EventsApi
from trevol._generado.api.general_api import GeneralApi
from trevol._generado.api.invoices_api import InvoicesApi
from trevol._generado.api.payroll_adjustments_api import PayrollAdjustmentsApi
from trevol._generado.api.payrolls_api import PayrollsApi
from trevol._generado.api.radian_events_api import RadianEventsApi
from trevol._generado.api.requests_api import RequestsApi
from trevol._generado.api.support_document_adjustments_api import SupportDocumentAdjustmentsApi
from trevol._generado.api.support_documents_api import SupportDocumentsApi
from trevol._generado.api.webhook_endpoints_api import WebhookEndpointsApi
from trevol._generado.api.customers_api import CustomersApi
from trevol._generado.api.dian_documents_api import DianDocumentsApi
from trevol._generado.api.dian_syncs_api import DianSyncsApi
from trevol._generado.api.invoice_batches_api import InvoiceBatchesApi
from trevol._generado.api.numbering_associations_api import NumberingAssociationsApi
from trevol._generado.api.numbering_ranges_api import NumberingRangesApi
from trevol._generado.api.numbering_requests_api import NumberingRequestsApi
from trevol._generado.api.paper_numbering_ranges_api import PaperNumberingRangesApi
from trevol._generado.api.products_api import ProductsApi
from trevol._generado.api.radian_status_api import RadianStatusApi
from trevol._generado.api.report_runs_api import ReportRunsApi
from trevol._generado.api.reports_api import ReportsApi
from trevol._generado.api.catalogs_api import CatalogsApi
from trevol._generado.api.company_settings_api import CompanySettingsApi
from trevol._generado.api.pdf_designs_api import PdfDesignsApi
from trevol._generado.api.pdf_templates_api import PdfTemplatesApi
from trevol._generado.tablas import API_VERSION, VERSION

from .errores import ConfigurationError
from .llave import Entorno, TipoDeLlave, analizar_llave, validar_empresa
from .paginacion import paginar
from .transporte import ClienteApi, Opciones, configuracion

URL_BASE = "https://api.trevol.si/v1"
_COMPANY_CON_TVL = "company solo aplica a una llave de administración (tva_…): una llave tvl_ ya es de una empresa."


class Trevol:
    """El cliente de la API de Trevol. Una propiedad por recurso (`invoices`, `credit_notes`, …), cada una con los métodos generados de la
    especificación (`create_invoice`, `list_invoices`, `retrieve_invoice`…).

    Con una llave de administración (`tva_test_…` o `tva_live_…`) están además `account` (las rutas `/v1/account/*`) y las rutas de una
    empresa, a la que se llega con `company` o con `with_company("com_…")`: el SDK manda `Trevol-Company` y `Trevol-Environment`.

    Args:
        api_key: `tvl_test_…` o `tvl_live_…` (la llave de una empresa), o `tva_test_…` o `tva_live_…` (la llave de administración de
            una cuenta); si falta se lee `TREVOL_API_KEY`.
        company: solo con una llave de administración: el `com_…` de la empresa a la que van las rutas de una empresa. Sin ella, esas
            rutas lanzan `ConfigurationError` antes de llamar (las de `account` no la necesitan).
        api_version: el valor de `Trevol-Version` en cada petición. Por defecto la versión con que se generó este SDK (`API_VERSION`).
        max_retries: reintentos tras el primer intento (3 intentos en total por defecto). 0 los apaga.
        timeout: segundos por intento. Por defecto 65, como el playground.
        max_retry_after: si `Retry-After` pide esperar más segundos que esto, no se espera: se lanza el error con `retry_after`.
        base_url: por defecto https://api.trevol.si/v1 (para un servidor simulado en las pruebas).
        environment: si se pasa y la llave no coincide, `ConfigurationError` ANTES de llamar.
        proxy: URL de un proxy HTTP(S) o SOCKS (p. ej. "http://proxy.miempresa.co:3128").
    """

    environment: Entorno
    api_version: str

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        company: Optional[str] = None,
        api_version: Optional[str] = None,
        max_retries: int = 2,
        timeout: float = 65.0,
        max_retry_after: float = 60.0,
        base_url: str = URL_BASE,
        environment: Optional[Entorno] = None,
        proxy: Optional[str] = None,
        _internos: Optional[dict[str, Callable[..., Any]]] = None,
    ) -> None:
        llave = api_key if api_key is not None else os.environ.get("TREVOL_API_KEY")
        if llave is None or llave == "":
            raise ConfigurationError("Falta la llave de la API: pásala a Trevol(api_key=...) o define la variable de entorno TREVOL_API_KEY.")
        tipo, self.environment = analizar_llave(llave)
        if environment is not None and environment != self.environment:
            prefijo = "tvl" if tipo == "api" else "tva"
            raise ConfigurationError(
                f"Pediste el entorno «{environment}» pero la llave es de «{self.environment}»"
                f" ({f'{prefijo}_test_ = habilitación' if self.environment == 'test' else f'{prefijo}_live_ = producción'})."
            )
        if company is not None:
            if tipo != "account":
                raise ConfigurationError(_COMPANY_CON_TVL)
            company = validar_empresa(company)
        self._key_type: TipoDeLlave = tipo
        self._company: Optional[str] = company
        self.api_version = api_version or API_VERSION
        i = _internos or {}
        extra = {k: v for k, v in {"sleep": i.get("sleep"), "random": i.get("random"), "uuid": i.get("uuid")}.items() if v is not None}
        opciones = Opciones(
            llave=llave.strip(), api_version=self.api_version,
            user_agent=f"trevol-python/{VERSION} (python {platform.python_version()}; +https://platform.trevol.si/docs)",
            max_reintentos=max_retries, timeout=timeout, max_retry_after=max_retry_after, tipo=tipo, entorno=self.environment, **extra,
        )
        self._montar(ClienteApi(configuracion(base_url.rstrip("/"), proxy), opciones, company))

    def _montar(self, cliente: ClienteApi) -> None:
        self._cliente = cliente
        self.account = AccountApi(cliente)
        self.balance = BalanceApi(cliente)
        self.credit_notes = CreditNotesApi(cliente)
        self.debit_notes = DebitNotesApi(cliente)
        self.equivalent_document_adjustments = EquivalentDocumentAdjustmentsApi(cliente)
        self.equivalent_documents = EquivalentDocumentsApi(cliente)
        self.events = EventsApi(cliente)
        self.general = GeneralApi(cliente)
        self.invoices = InvoicesApi(cliente)
        self.payroll_adjustments = PayrollAdjustmentsApi(cliente)
        self.payrolls = PayrollsApi(cliente)
        self.radian_events = RadianEventsApi(cliente)
        self.requests = RequestsApi(cliente)
        self.support_document_adjustments = SupportDocumentAdjustmentsApi(cliente)
        self.support_documents = SupportDocumentsApi(cliente)
        self.webhook_endpoints = WebhookEndpointsApi(cliente)
        # La API de noviembre de 2026 (docs/api/34 a 39).
        self.customers = CustomersApi(cliente)
        self.dian_documents = DianDocumentsApi(cliente)
        self.dian_syncs = DianSyncsApi(cliente)
        self.invoice_batches = InvoiceBatchesApi(cliente)
        self.numbering_associations = NumberingAssociationsApi(cliente)
        self.numbering_ranges = NumberingRangesApi(cliente)
        self.numbering_requests = NumberingRequestsApi(cliente)
        self.paper_numbering_ranges = PaperNumberingRangesApi(cliente)
        self.products = ProductsApi(cliente)
        self.radian_status = RadianStatusApi(cliente)
        self.report_runs = ReportRunsApi(cliente)
        self.reports = ReportsApi(cliente)
        # 0.4.0: las listas de valores y el diseño del PDF (plantillas, diseños, ajustes y logo de la empresa).
        self.catalogs = CatalogsApi(cliente)
        self.company_settings = CompanySettingsApi(cliente)
        self.pdf_designs = PdfDesignsApi(cliente)
        self.pdf_templates = PdfTemplatesApi(cliente)

    @property
    def key_type(self) -> TipoDeLlave:
        """`api` con una llave `tvl_` (de una empresa) y `account` con una `tva_` (de administración)."""
        return self._key_type

    @property
    def company(self) -> Optional[str]:
        """El `com_…` al que van las rutas de una empresa con una llave de administración; `None` si no hay."""
        return self._company

    def with_company(self, company: str) -> "Trevol":
        """Un cliente para OTRA empresa de la cuenta, con la misma llave de administración, opciones y conexiones (es barato):
        `trevol.with_company("com_…").invoices.list_invoices()`. Con una llave `tvl_`, `ConfigurationError`."""
        if self._key_type != "account":
            raise ConfigurationError(_COMPANY_CON_TVL)
        empresa = validar_empresa(company)
        otro = object.__new__(type(self))
        otro.environment, otro.api_version = self.environment, self.api_version
        otro._key_type, otro._company = self._key_type, empresa
        otro._montar(self._cliente.derivar(empresa))
        return otro

    def paginate(self, pagina: Callable[[Optional[str]], Any]) -> Iterator[Any]:
        """Recorre todas las páginas de un listado, perezosamente:
        `for f in trevol.paginate(lambda cursor: trevol.invoices.list_invoices(limit=100, starting_after=cursor)): ...`"""
        return paginar(pagina)

    def __repr__(self) -> str:                      # la llave no se guarda en el objeto, pero un repr nunca debe enseñar nada sensible
        empresa = f" company={self._company!r}" if self._company else ""
        return f"<Trevol key_type={self._key_type!r} environment={self.environment!r}{empresa} api_version={self.api_version!r}>"
