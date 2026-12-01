"""Generado por sdks/herramientas/tablas.mjs desde la especificación. No editar: se borra y se vuelve a escribir."""

from __future__ import annotations

from trevol._generado.models.balance_event_data import BalanceEventData
from trevol._generado.models.catalog_event_data import CatalogEventData
from trevol._generado.models.certificate_event_data import CertificateEventData
from trevol._generado.models.dian_document_event_data import DianDocumentEventData
from trevol._generado.models.dian_sync_event_data import DianSyncEventData
from trevol._generado.models.document_event_data import DocumentEventData
from trevol._generado.models.equivalent_document_event_data import EquivalentDocumentEventData
from trevol._generado.models.invoice_batch_event_data import InvoiceBatchEventData
from trevol._generado.models.invoice_contingency_event_data import InvoiceContingencyEventData
from trevol._generado.models.numbering_expiring_event_data import NumberingExpiringEventData
from trevol._generado.models.numbering_low_event_data import NumberingLowEventData
from trevol._generado.models.numbering_range_event_data import NumberingRangeEventData
from trevol._generado.models.numbering_range_exhausted_event_data import NumberingRangeExhaustedEventData
from trevol._generado.models.numbering_request_event_data import NumberingRequestEventData
from trevol._generado.models.payroll_event_data import PayrollEventData
from trevol._generado.models.radian_event_data import RadianEventData
from trevol._generado.models.report_run_event_data import ReportRunEventData
from trevol._generado.models.support_document_event_data import SupportDocumentEventData
from trevol._generado.models.test_event_data import TestEventData

VERSION = "0.8.0"
API_VERSION = "2026-11-28"

# seguro: GET, preview, PATCH y todo POST/PUT con Idempotency-Key que no devuelva un secreto una sola vez. solo_429: el resto.
# llave: api_o_administracion (tvl_, o tva_ con Trevol-Company y Trevol-Environment), administracion (solo tva_) o ninguna.
OPERACIONES = [
    {
        "operationId": "acceptDianDocument",
        "metodo": "POST",
        "ruta": "/dian_documents/{id}/accept",
        "recurso": "DianDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "acknowledgeDianDocument",
        "metodo": "POST",
        "ruta": "/dian_documents/{id}/acknowledge",
        "recurso": "DianDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "archivePdfDesign",
        "metodo": "POST",
        "ruta": "/pdf_designs/{id}/archive",
        "recurso": "PdfDesigns",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "associateNumberingRange",
        "metodo": "POST",
        "ruta": "/numbering_ranges/{id}/associate",
        "recurso": "NumberingRanges",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "cancelNumberingRequest",
        "metodo": "POST",
        "ruta": "/numbering_requests/{id}/cancel",
        "recurso": "NumberingRequests",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "claimDianDocument",
        "metodo": "POST",
        "ruta": "/dian_documents/{id}/claim",
        "recurso": "DianDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "confirmDianDocumentReceipt",
        "metodo": "POST",
        "ruta": "/dian_documents/{id}/confirm_receipt",
        "recurso": "DianDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctCreditNote",
        "metodo": "PUT",
        "ruta": "/credit_notes/{id}",
        "recurso": "CreditNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctDebitNote",
        "metodo": "PUT",
        "ruta": "/debit_notes/{id}",
        "recurso": "DebitNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctEquivalentDocument",
        "metodo": "PUT",
        "ruta": "/equivalent_documents/{id}",
        "recurso": "EquivalentDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctEquivalentDocumentAdjustment",
        "metodo": "PUT",
        "ruta": "/equivalent_document_adjustments/{id}",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctInvoice",
        "metodo": "PUT",
        "ruta": "/invoices/{id}",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctPayroll",
        "metodo": "PUT",
        "ruta": "/payrolls/{id}",
        "recurso": "Payrolls",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctPayrollAdjustment",
        "metodo": "PUT",
        "ruta": "/payroll_adjustments/{id}",
        "recurso": "PayrollAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctSupportDocument",
        "metodo": "PUT",
        "ruta": "/support_documents/{id}",
        "recurso": "SupportDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "correctSupportDocumentAdjustment",
        "metodo": "PUT",
        "ruta": "/support_document_adjustments/{id}",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createAccountCompany",
        "metodo": "POST",
        "ruta": "/account/companies",
        "recurso": "Account",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "createAccountCompanyApiKey",
        "metodo": "POST",
        "ruta": "/account/companies/{id}/api_keys",
        "recurso": "Account",
        "idempotente": True,
        "reintento": "solo_429",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "createBalanceTopUp",
        "metodo": "POST",
        "ruta": "/balance/top_ups",
        "recurso": "Balance",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createCreditNote",
        "metodo": "POST",
        "ruta": "/credit_notes",
        "recurso": "CreditNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createCustomer",
        "metodo": "POST",
        "ruta": "/customers",
        "recurso": "Customers",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createDebitNote",
        "metodo": "POST",
        "ruta": "/debit_notes",
        "recurso": "DebitNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createDianSync",
        "metodo": "POST",
        "ruta": "/dian_syncs",
        "recurso": "DianSyncs",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createEquivalentDocument",
        "metodo": "POST",
        "ruta": "/equivalent_documents",
        "recurso": "EquivalentDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createEquivalentDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/equivalent_document_adjustments",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createInvoice",
        "metodo": "POST",
        "ruta": "/invoices",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createInvoiceBatch",
        "metodo": "POST",
        "ruta": "/invoice_batches",
        "recurso": "InvoiceBatches",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createInvoiceCreditNote",
        "metodo": "POST",
        "ruta": "/invoices/{id}/credit_notes",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createInvoiceTacitAcceptance",
        "metodo": "POST",
        "ruta": "/invoices/{id}/tacit_acceptance",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createNumberingRequest",
        "metodo": "POST",
        "ruta": "/numbering_requests",
        "recurso": "NumberingRequests",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createPaperNumberingRange",
        "metodo": "POST",
        "ruta": "/paper_numbering_ranges",
        "recurso": "PaperNumberingRanges",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createPayroll",
        "metodo": "POST",
        "ruta": "/payrolls",
        "recurso": "Payrolls",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createPayrollAdjustment",
        "metodo": "POST",
        "ruta": "/payroll_adjustments",
        "recurso": "PayrollAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createPdfDesign",
        "metodo": "POST",
        "ruta": "/pdf_designs",
        "recurso": "PdfDesigns",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createProduct",
        "metodo": "POST",
        "ruta": "/products",
        "recurso": "Products",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createRadianEvent",
        "metodo": "POST",
        "ruta": "/radian_events",
        "recurso": "RadianEvents",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createReportRun",
        "metodo": "POST",
        "ruta": "/report_runs",
        "recurso": "ReportRuns",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createSupportDocument",
        "metodo": "POST",
        "ruta": "/support_documents",
        "recurso": "SupportDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createSupportDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/support_document_adjustments",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "createWebhookEndpoint",
        "metodo": "POST",
        "ruta": "/webhook_endpoints",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "deactivatePaperNumberingRange",
        "metodo": "POST",
        "ruta": "/paper_numbering_ranges/{id}/deactivate",
        "recurso": "PaperNumberingRanges",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "deleteCompanyLogo",
        "metodo": "DELETE",
        "ruta": "/company/logo",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "deleteWebhookEndpoint",
        "metodo": "DELETE",
        "ruta": "/webhook_endpoints/{id}",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadCreditNoteDianResponse",
        "metodo": "GET",
        "ruta": "/credit_notes/{id}/dian_response",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadCreditNotePdf",
        "metodo": "GET",
        "ruta": "/credit_notes/{id}/pdf",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadCreditNoteXml",
        "metodo": "GET",
        "ruta": "/credit_notes/{id}/xml",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadCreditNoteZip",
        "metodo": "GET",
        "ruta": "/credit_notes/{id}/zip",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDebitNoteDianResponse",
        "metodo": "GET",
        "ruta": "/debit_notes/{id}/dian_response",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDebitNotePdf",
        "metodo": "GET",
        "ruta": "/debit_notes/{id}/pdf",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDebitNoteXml",
        "metodo": "GET",
        "ruta": "/debit_notes/{id}/xml",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDebitNoteZip",
        "metodo": "GET",
        "ruta": "/debit_notes/{id}/zip",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDianDocumentPdf",
        "metodo": "GET",
        "ruta": "/dian_documents/{id}/pdf",
        "recurso": "DianDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadDianDocumentXml",
        "metodo": "GET",
        "ruta": "/dian_documents/{id}/xml",
        "recurso": "DianDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentAdjustmentDianResponse",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments/{id}/dian_response",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentAdjustmentPdf",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments/{id}/pdf",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentAdjustmentXml",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments/{id}/xml",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentAdjustmentZip",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments/{id}/zip",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentDianResponse",
        "metodo": "GET",
        "ruta": "/equivalent_documents/{id}/dian_response",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentPdf",
        "metodo": "GET",
        "ruta": "/equivalent_documents/{id}/pdf",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentXml",
        "metodo": "GET",
        "ruta": "/equivalent_documents/{id}/xml",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadEquivalentDocumentZip",
        "metodo": "GET",
        "ruta": "/equivalent_documents/{id}/zip",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadInvoiceDianResponse",
        "metodo": "GET",
        "ruta": "/invoices/{id}/dian_response",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadInvoicePdf",
        "metodo": "GET",
        "ruta": "/invoices/{id}/pdf",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "pdf",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadInvoiceXml",
        "metodo": "GET",
        "ruta": "/invoices/{id}/xml",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadInvoiceZip",
        "metodo": "GET",
        "ruta": "/invoices/{id}/zip",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollAdjustmentDianResponse",
        "metodo": "GET",
        "ruta": "/payroll_adjustments/{id}/dian_response",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollAdjustmentXml",
        "metodo": "GET",
        "ruta": "/payroll_adjustments/{id}/xml",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollAdjustmentZip",
        "metodo": "GET",
        "ruta": "/payroll_adjustments/{id}/zip",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollDianResponse",
        "metodo": "GET",
        "ruta": "/payrolls/{id}/dian_response",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollXml",
        "metodo": "GET",
        "ruta": "/payrolls/{id}/xml",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadPayrollZip",
        "metodo": "GET",
        "ruta": "/payrolls/{id}/zip",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "zip",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadRadianEventXml",
        "metodo": "GET",
        "ruta": "/radian_events/{id}/xml",
        "recurso": "RadianEvents",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadSupportDocumentAdjustmentDianResponse",
        "metodo": "GET",
        "ruta": "/support_document_adjustments/{id}/dian_response",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadSupportDocumentAdjustmentXml",
        "metodo": "GET",
        "ruta": "/support_document_adjustments/{id}/xml",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadSupportDocumentDianResponse",
        "metodo": "GET",
        "ruta": "/support_documents/{id}/dian_response",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "downloadSupportDocumentXml",
        "metodo": "GET",
        "ruta": "/support_documents/{id}/xml",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "xml",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "exportDocuments",
        "metodo": "GET",
        "ruta": "/reports/documents",
        "recurso": "Reports",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "csv",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "getDianDocument",
        "metodo": "GET",
        "ruta": "/dian_documents/{id}",
        "recurso": "DianDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "getDianSync",
        "metodo": "GET",
        "ruta": "/dian_syncs/{id}",
        "recurso": "DianSyncs",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "getHealth",
        "metodo": "GET",
        "ruta": "/health",
        "recurso": "General",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "ninguna"
    },
    {
        "operationId": "getRadianStatus",
        "metodo": "GET",
        "ruta": "/radian_status",
        "recurso": "RadianStatus",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listAccountCompanies",
        "metodo": "GET",
        "ruta": "/account/companies",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "listAccountCompanyApiKeys",
        "metodo": "GET",
        "ruta": "/account/companies/{id}/api_keys",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "listAccountDianDocuments",
        "metodo": "GET",
        "ruta": "/account/dian_documents",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "listAccountRadianEvents",
        "metodo": "GET",
        "ruta": "/account/radian_events",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "listAccountRequests",
        "metodo": "GET",
        "ruta": "/account/requests",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "listBalanceTransactions",
        "metodo": "GET",
        "ruta": "/balance/transactions",
        "recurso": "Balance",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listCatalogEntries",
        "metodo": "GET",
        "ruta": "/catalogs/{name}",
        "recurso": "Catalogs",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listCatalogs",
        "metodo": "GET",
        "ruta": "/catalogs",
        "recurso": "Catalogs",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listCreditNotes",
        "metodo": "GET",
        "ruta": "/credit_notes",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listCustomers",
        "metodo": "GET",
        "ruta": "/customers",
        "recurso": "Customers",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listDebitNotes",
        "metodo": "GET",
        "ruta": "/debit_notes",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listDianDocuments",
        "metodo": "GET",
        "ruta": "/dian_documents",
        "recurso": "DianDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listDianSyncs",
        "metodo": "GET",
        "ruta": "/dian_syncs",
        "recurso": "DianSyncs",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listEquivalentDocumentAdjustments",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listEquivalentDocuments",
        "metodo": "GET",
        "ruta": "/equivalent_documents",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listEvents",
        "metodo": "GET",
        "ruta": "/events",
        "recurso": "Events",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listInvoiceBatches",
        "metodo": "GET",
        "ruta": "/invoice_batches",
        "recurso": "InvoiceBatches",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listInvoices",
        "metodo": "GET",
        "ruta": "/invoices",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listNumberingRanges",
        "metodo": "GET",
        "ruta": "/numbering_ranges",
        "recurso": "NumberingRanges",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listNumberingRequests",
        "metodo": "GET",
        "ruta": "/numbering_requests",
        "recurso": "NumberingRequests",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listPaperNumberingRanges",
        "metodo": "GET",
        "ruta": "/paper_numbering_ranges",
        "recurso": "PaperNumberingRanges",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listPayrollAdjustments",
        "metodo": "GET",
        "ruta": "/payroll_adjustments",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listPayrolls",
        "metodo": "GET",
        "ruta": "/payrolls",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listPdfDesigns",
        "metodo": "GET",
        "ruta": "/pdf_designs",
        "recurso": "PdfDesigns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listPdfTemplates",
        "metodo": "GET",
        "ruta": "/pdf_templates",
        "recurso": "PdfTemplates",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listProducts",
        "metodo": "GET",
        "ruta": "/products",
        "recurso": "Products",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listRadianEvents",
        "metodo": "GET",
        "ruta": "/radian_events",
        "recurso": "RadianEvents",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listReportRuns",
        "metodo": "GET",
        "ruta": "/report_runs",
        "recurso": "ReportRuns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listRequests",
        "metodo": "GET",
        "ruta": "/requests",
        "recurso": "Requests",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listSupportDocumentAdjustments",
        "metodo": "GET",
        "ruta": "/support_document_adjustments",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listSupportDocuments",
        "metodo": "GET",
        "ruta": "/support_documents",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listWebhookEndpointDeliveries",
        "metodo": "GET",
        "ruta": "/webhook_endpoints/{id}/deliveries",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "listWebhookEndpoints",
        "metodo": "GET",
        "ruta": "/webhook_endpoints",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "markNumberingRequestSubmitted",
        "metodo": "POST",
        "ruta": "/numbering_requests/{id}/submitted",
        "recurso": "NumberingRequests",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewCreditNote",
        "metodo": "POST",
        "ruta": "/credit_notes/preview",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewDebitNote",
        "metodo": "POST",
        "ruta": "/debit_notes/preview",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewEquivalentDocument",
        "metodo": "POST",
        "ruta": "/equivalent_documents/preview",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewEquivalentDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/equivalent_document_adjustments/preview",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewInvoice",
        "metodo": "POST",
        "ruta": "/invoices/preview",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewPayroll",
        "metodo": "POST",
        "ruta": "/payrolls/preview",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewPayrollAdjustment",
        "metodo": "POST",
        "ruta": "/payroll_adjustments/preview",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewSupportDocument",
        "metodo": "POST",
        "ruta": "/support_documents/preview",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "previewSupportDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/support_document_adjustments/preview",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "refreshNumberingRanges",
        "metodo": "POST",
        "ruta": "/numbering_ranges/refresh",
        "recurso": "NumberingRanges",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "requestDianDocumentPdf",
        "metodo": "POST",
        "ruta": "/dian_documents/{id}/pdf",
        "recurso": "DianDocuments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "resendEvent",
        "metodo": "POST",
        "ruta": "/events/{id}/resend",
        "recurso": "Events",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveAccount",
        "metodo": "GET",
        "ruta": "/account",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "retrieveAccountCompany",
        "metodo": "GET",
        "ruta": "/account/companies/{id}",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "retrieveBalance",
        "metodo": "GET",
        "ruta": "/balance",
        "recurso": "Balance",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveCompany",
        "metodo": "GET",
        "ruta": "/company",
        "recurso": "General",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveCompanyLogo",
        "metodo": "GET",
        "ruta": "/company/logo",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveCompanyLogoFile",
        "metodo": "GET",
        "ruta": "/company/logo/file",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "seguro",
        "binario": "png",
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveCreditNote",
        "metodo": "GET",
        "ruta": "/credit_notes/{id}",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveCustomer",
        "metodo": "GET",
        "ruta": "/customers/{id}",
        "recurso": "Customers",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveDebitNote",
        "metodo": "GET",
        "ruta": "/debit_notes/{id}",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveDianAcquirer",
        "metodo": "GET",
        "ruta": "/dian/acquirer",
        "recurso": "General",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveEquivalentDocument",
        "metodo": "GET",
        "ruta": "/equivalent_documents/{id}",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveEquivalentDocumentAdjustment",
        "metodo": "GET",
        "ruta": "/equivalent_document_adjustments/{id}",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveEvent",
        "metodo": "GET",
        "ruta": "/events/{id}",
        "recurso": "Events",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveInvoice",
        "metodo": "GET",
        "ruta": "/invoices/{id}",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveInvoiceBatch",
        "metodo": "GET",
        "ruta": "/invoice_batches/{id}",
        "recurso": "InvoiceBatches",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveInvoiceTacitAcceptance",
        "metodo": "GET",
        "ruta": "/invoices/{id}/tacit_acceptance",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveNumberingAssociation",
        "metodo": "GET",
        "ruta": "/numbering_associations/{id}",
        "recurso": "NumberingAssociations",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveNumberingRange",
        "metodo": "GET",
        "ruta": "/numbering_ranges/{id}",
        "recurso": "NumberingRanges",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveNumberingRequest",
        "metodo": "GET",
        "ruta": "/numbering_requests/{id}",
        "recurso": "NumberingRequests",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrievePaperNumberingRange",
        "metodo": "GET",
        "ruta": "/paper_numbering_ranges/{id}",
        "recurso": "PaperNumberingRanges",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrievePayroll",
        "metodo": "GET",
        "ruta": "/payrolls/{id}",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrievePayrollAdjustment",
        "metodo": "GET",
        "ruta": "/payroll_adjustments/{id}",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrievePdfDesign",
        "metodo": "GET",
        "ruta": "/pdf_designs/{id}",
        "recurso": "PdfDesigns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrievePdfSettings",
        "metodo": "GET",
        "ruta": "/company/pdf_settings",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveProduct",
        "metodo": "GET",
        "ruta": "/products/{id}",
        "recurso": "Products",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveRadianEvent",
        "metodo": "GET",
        "ruta": "/radian_events/{id}",
        "recurso": "RadianEvents",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveReportRun",
        "metodo": "GET",
        "ruta": "/report_runs/{id}",
        "recurso": "ReportRuns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveReportRunFile",
        "metodo": "GET",
        "ruta": "/report_runs/{id}/file",
        "recurso": "ReportRuns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveSupportDocument",
        "metodo": "GET",
        "ruta": "/support_documents/{id}",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveSupportDocumentAdjustment",
        "metodo": "GET",
        "ruta": "/support_document_adjustments/{id}",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveTacitAcceptanceByCufe",
        "metodo": "GET",
        "ruta": "/radian_events/tacit_acceptance",
        "recurso": "RadianEvents",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveTaxSummary",
        "metodo": "GET",
        "ruta": "/reports/tax_summary",
        "recurso": "Reports",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retrieveWebhookEndpoint",
        "metodo": "GET",
        "ruta": "/webhook_endpoints/{id}",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "retryNumberingRequestAutomatic",
        "metodo": "POST",
        "ruta": "/numbering_requests/{id}/retry_automatic",
        "recurso": "NumberingRequests",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "revokeAccountCompanyApiKey",
        "metodo": "DELETE",
        "ruta": "/account/companies/{id}/api_keys/{key_id}",
        "recurso": "Account",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "administracion"
    },
    {
        "operationId": "rotateWebhookEndpointSecret",
        "metodo": "POST",
        "ruta": "/webhook_endpoints/{id}/rotate_secret",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendCreditNote",
        "metodo": "POST",
        "ruta": "/credit_notes/{id}/send",
        "recurso": "CreditNotes",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendCreditNoteEmail",
        "metodo": "POST",
        "ruta": "/credit_notes/{id}/email",
        "recurso": "CreditNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendDebitNote",
        "metodo": "POST",
        "ruta": "/debit_notes/{id}/send",
        "recurso": "DebitNotes",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendDebitNoteEmail",
        "metodo": "POST",
        "ruta": "/debit_notes/{id}/email",
        "recurso": "DebitNotes",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendEquivalentDocument",
        "metodo": "POST",
        "ruta": "/equivalent_documents/{id}/send",
        "recurso": "EquivalentDocuments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendEquivalentDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/equivalent_document_adjustments/{id}/send",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendEquivalentDocumentAdjustmentEmail",
        "metodo": "POST",
        "ruta": "/equivalent_document_adjustments/{id}/email",
        "recurso": "EquivalentDocumentAdjustments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendEquivalentDocumentEmail",
        "metodo": "POST",
        "ruta": "/equivalent_documents/{id}/email",
        "recurso": "EquivalentDocuments",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendInvoice",
        "metodo": "POST",
        "ruta": "/invoices/{id}/send",
        "recurso": "Invoices",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendInvoiceEmail",
        "metodo": "POST",
        "ruta": "/invoices/{id}/email",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendPayroll",
        "metodo": "POST",
        "ruta": "/payrolls/{id}/send",
        "recurso": "Payrolls",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendPayrollAdjustment",
        "metodo": "POST",
        "ruta": "/payroll_adjustments/{id}/send",
        "recurso": "PayrollAdjustments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendRadianEvent",
        "metodo": "POST",
        "ruta": "/radian_events/{id}/send",
        "recurso": "RadianEvents",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendSupportDocument",
        "metodo": "POST",
        "ruta": "/support_documents/{id}/send",
        "recurso": "SupportDocuments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "sendSupportDocumentAdjustment",
        "metodo": "POST",
        "ruta": "/support_document_adjustments/{id}/send",
        "recurso": "SupportDocumentAdjustments",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "testWebhookEndpoint",
        "metodo": "POST",
        "ruta": "/webhook_endpoints/{id}/test",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updateCompanyLogo",
        "metodo": "PUT",
        "ruta": "/company/logo",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "solo_429",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updateCustomer",
        "metodo": "PATCH",
        "ruta": "/customers/{id}",
        "recurso": "Customers",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updatePaperNumberingRange",
        "metodo": "PATCH",
        "ruta": "/paper_numbering_ranges/{id}",
        "recurso": "PaperNumberingRanges",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updatePdfDesign",
        "metodo": "PATCH",
        "ruta": "/pdf_designs/{id}",
        "recurso": "PdfDesigns",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updatePdfSettings",
        "metodo": "PATCH",
        "ruta": "/company/pdf_settings",
        "recurso": "CompanySettings",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updateProduct",
        "metodo": "PATCH",
        "ruta": "/products/{id}",
        "recurso": "Products",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "updateWebhookEndpoint",
        "metodo": "PATCH",
        "ruta": "/webhook_endpoints/{id}",
        "recurso": "WebhookEndpoints",
        "idempotente": False,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    },
    {
        "operationId": "voidInvoice",
        "metodo": "POST",
        "ruta": "/invoices/{id}/void",
        "recurso": "Invoices",
        "idempotente": True,
        "reintento": "seguro",
        "binario": None,
        "llave": "api_o_administracion"
    }
]

# El nombre de cada etiqueta del SDK (una propiedad del cliente por etiqueta, en snake_case).
ETIQUETAS = [
    "Account",
    "Balance",
    "Catalogs",
    "CompanySettings",
    "CreditNotes",
    "Customers",
    "DebitNotes",
    "DianDocuments",
    "DianSyncs",
    "EquivalentDocumentAdjustments",
    "EquivalentDocuments",
    "Events",
    "General",
    "InvoiceBatches",
    "Invoices",
    "NumberingAssociations",
    "NumberingRanges",
    "NumberingRequests",
    "PaperNumberingRanges",
    "PayrollAdjustments",
    "Payrolls",
    "PdfDesigns",
    "PdfTemplates",
    "Products",
    "RadianEvents",
    "RadianStatus",
    "ReportRuns",
    "Reports",
    "Requests",
    "SupportDocumentAdjustments",
    "SupportDocuments",
    "WebhookEndpoints"
]

# code de problem+json -> clase de error
CLASE_POR_CODE = {
    "authentication_required": "AuthenticationError",
    "invalid_api_key": "AuthenticationError",
    "permission_denied": "PermissionDeniedError",
    "not_found": "NotFoundError",
    "method_not_allowed": "InvalidRequestError",
    "unsupported_version": "InvalidRequestError",
    "invalid_json": "InvalidRequestError",
    "invalid_request": "InvalidRequestError",
    "idempotency_key_required": "InvalidRequestError",
    "idempotency_key_reused": "IdempotencyError",
    "validation_error": "ValidationError",
    "logo_invalid": "ValidationError",
    "pdf_design_invalid": "ValidationError",
    "external_id_in_use": "ConflictError",
    "invalid_state": "ConflictError",
    "duplicate_document": "ConflictError",
    "request_in_progress": "ConflictError",
    "previous_event_pending": "ConflictError",
    "file_unavailable": "ConflictError",
    "webhook_limit_reached": "ConflictError",
    "duplicate_customer": "ConflictError",
    "duplicate_product": "ConflictError",
    "company_busy": "ConflictError",
    "confirmation_required": "ConflictError",
    "numbering_request_in_progress": "ConflictError",
    "range_protected": "ConflictError",
    "paper_numbering_limit_reached": "ConflictError",
    "company_exists": "ConflictError",
    "key_limit_reached": "ConflictError",
    "pdf_design_limit_reached": "ConflictError",
    "pdf_design_in_use": "ConflictError",
    "pdf_design_outdated": "ConflictError",
    "pdf_design_archived": "ConflictError",
    "company_not_enabled": "PreconditionError",
    "numbering_unavailable": "PreconditionError",
    "certificate_problem": "PreconditionError",
    "tacit_acceptance_not_due": "PreconditionError",
    "automatic_mode_unavailable": "PreconditionError",
    "portal_read_required": "PreconditionError",
    "report_too_large": "PreconditionError",
    "dian_rejected": "DianRejectedError",
    "insufficient_balance": "BalanceError",
    "top_up_below_minimum": "BalanceError",
    "top_up_above_maximum": "BalanceError",
    "top_ups_unavailable": "BalanceError",
    "rate_limited": "RateLimitError",
    "company_limit_reached": "RateLimitError",
    "dian_unavailable": "DianUnavailableError",
    "internal_error": "InternalServerError"
}

# Estado HTTP -> clase de error (cuando no hay un code conocido; 5xx en general)
CLASE_POR_ESTADO = {
    "400": "InvalidRequestError",
    "401": "AuthenticationError",
    "402": "BalanceError",
    "403": "PermissionDeniedError",
    "404": "NotFoundError",
    "409": "ConflictError",
    "422": "ValidationError",
    "429": "RateLimitError",
    "5xx": "InternalServerError"
}

# Event.type -> el modelo de su `data`
EVENTO_MODELOS = {
    "balance.low": BalanceEventData,
    "certificate.expiring": CertificateEventData,
    "credit_note.accepted": DocumentEventData,
    "credit_note.delivered": DocumentEventData,
    "credit_note.email_bounced": DocumentEventData,
    "credit_note.email_failed": DocumentEventData,
    "credit_note.error": DocumentEventData,
    "credit_note.rejected": DocumentEventData,
    "customer.created": CatalogEventData,
    "customer.deactivated": CatalogEventData,
    "customer.updated": CatalogEventData,
    "debit_note.accepted": DocumentEventData,
    "debit_note.delivered": DocumentEventData,
    "debit_note.email_bounced": DocumentEventData,
    "debit_note.email_failed": DocumentEventData,
    "debit_note.error": DocumentEventData,
    "debit_note.rejected": DocumentEventData,
    "dian_document.received": DianDocumentEventData,
    "dian_sync.completed": DianSyncEventData,
    "dian_sync.failed": DianSyncEventData,
    "equivalent_document.accepted": EquivalentDocumentEventData,
    "equivalent_document.delivered": EquivalentDocumentEventData,
    "equivalent_document.email_bounced": EquivalentDocumentEventData,
    "equivalent_document.email_failed": EquivalentDocumentEventData,
    "equivalent_document.error": EquivalentDocumentEventData,
    "equivalent_document.rejected": EquivalentDocumentEventData,
    "equivalent_document_adjustment.accepted": EquivalentDocumentEventData,
    "equivalent_document_adjustment.delivered": EquivalentDocumentEventData,
    "equivalent_document_adjustment.email_bounced": EquivalentDocumentEventData,
    "equivalent_document_adjustment.email_failed": EquivalentDocumentEventData,
    "equivalent_document_adjustment.error": EquivalentDocumentEventData,
    "equivalent_document_adjustment.rejected": EquivalentDocumentEventData,
    "invoice.accepted": DocumentEventData,
    "invoice.contingency": InvoiceContingencyEventData,
    "invoice.delivered": DocumentEventData,
    "invoice.email_bounced": DocumentEventData,
    "invoice.email_failed": DocumentEventData,
    "invoice.error": DocumentEventData,
    "invoice.rejected": DocumentEventData,
    "invoice_batch.completed": InvoiceBatchEventData,
    "numbering.expiring": NumberingExpiringEventData,
    "numbering.low": NumberingLowEventData,
    "numbering_range.associated": NumberingRangeEventData,
    "numbering_range.association_failed": NumberingRangeEventData,
    "numbering_range.exhausted": NumberingRangeExhaustedEventData,
    "numbering_request.action_required": NumberingRequestEventData,
    "numbering_request.canceled": NumberingRequestEventData,
    "numbering_request.failed": NumberingRequestEventData,
    "numbering_request.ready": NumberingRequestEventData,
    "payroll.accepted": PayrollEventData,
    "payroll.error": PayrollEventData,
    "payroll.rejected": PayrollEventData,
    "payroll_adjustment.accepted": PayrollEventData,
    "payroll_adjustment.error": PayrollEventData,
    "payroll_adjustment.rejected": PayrollEventData,
    "product.created": CatalogEventData,
    "product.deactivated": CatalogEventData,
    "product.updated": CatalogEventData,
    "radian_event.accepted": RadianEventData,
    "radian_event.error": RadianEventData,
    "radian_event.rejected": RadianEventData,
    "report.failed": ReportRunEventData,
    "report.ready": ReportRunEventData,
    "support_document.accepted": SupportDocumentEventData,
    "support_document.error": SupportDocumentEventData,
    "support_document.rejected": SupportDocumentEventData,
    "support_document_adjustment.accepted": SupportDocumentEventData,
    "support_document_adjustment.error": SupportDocumentEventData,
    "support_document_adjustment.rejected": SupportDocumentEventData,
    "webhook.test": TestEventData,
}
