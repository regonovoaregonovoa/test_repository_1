#!/usr/bin/env python3
"""
Ejemplos prácticos de uso del generador de workflows de n8n
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from workflow_generator import N8nWorkflowGenerator


def ejemplo_1_webhook_a_google_sheets():
    """
    Ejemplo 1: Webhook que guarda datos en Google Sheets
    Casos de uso: Formularios web, integraciones de apps
    """
    wf = N8nWorkflowGenerator(
        name="Webhook → Google Sheets",
        description="Recibe datos por webhook y los guarda en Google Sheets"
    )

    # Nodos
    webhook = wf.add_webhook_trigger("Recibir Formulario", path="formulario-contacto", method="POST")
    set_node = wf.add_set_node("Formatear Datos", {
        "nombre": "{{ $json.body.nombre }}",
        "email": "{{ $json.body.email }}",
        "mensaje": "{{ $json.body.mensaje }}",
        "fecha": "{{ $now }}"
    })
    sheets = wf.add_google_sheets_node("Guardar en Sheets", operation="append")

    # Conexiones
    wf.connect_nodes(webhook, set_node)
    wf.connect_nodes(set_node, sheets)

    # Guardar
    wf.save("n8n_generator/examples/webhook_to_sheets.json")
    print("\n")
    wf.print_configuration_notes()


def ejemplo_2_procesamiento_condicional():
    """
    Ejemplo 2: Procesamiento condicional con IF
    Casos de uso: Filtrar datos, enrutamiento de workflows
    """
    wf = N8nWorkflowGenerator(
        name="Procesamiento Condicional",
        description="Procesa datos de forma diferente según condiciones"
    )

    # Nodos
    webhook = wf.add_webhook_trigger("Recibir Datos", method="POST")
    if_node = wf.add_if_node("Verificar Urgencia", conditions=[{
        "id": "condition1",
        "leftValue": "={{ $json.body.urgencia }}",
        "rightValue": "alta",
        "operator": {
            "type": "string",
            "operation": "equals"
        }
    }])

    slack_urgente = wf.add_slack_node("Slack - Urgente",
                                      channel="#urgente",
                                      message="🚨 URGENTE: {{ $json.body.mensaje }}")

    email_normal = wf.add_gmail_node("Email - Normal",
                                     to_email="equipo@ejemplo.com")

    # Conexiones
    wf.connect_nodes(webhook, if_node)
    wf.connect_nodes(if_node, slack_urgente, source_output=0)  # Salida 'true'
    wf.connect_nodes(if_node, email_normal, source_output=1)   # Salida 'false'

    # Guardar
    wf.save("n8n_generator/examples/conditional_processing.json")
    print("\n")
    wf.print_configuration_notes()


def ejemplo_3_integracion_base_de_datos():
    """
    Ejemplo 3: Consulta BD y envío de resultados
    Casos de uso: Reportes automatizados, sincronización de datos
    """
    wf = N8nWorkflowGenerator(
        name="BD → Email Reporte",
        description="Consulta MySQL y envía reporte por email"
    )

    # Nodos
    trigger = wf.add_manual_trigger("Ejecutar Reporte")
    mysql = wf.add_mysql_node("Consultar Ventas",
                             query="SELECT * FROM ventas WHERE fecha = '{{ $today }}'")

    code = wf.add_code_node("Procesar Resultados", code="""
// Calcular totales y formatear datos
let total = 0;
for (const item of items) {
  total += item.json.monto;
}

return [{
  json: {
    fecha: new Date().toISOString(),
    total_ventas: total,
    num_transacciones: items.length,
    detalle: items.map(i => i.json)
  }
}];
""")

    gmail = wf.add_gmail_node("Enviar Reporte",
                             to_email="gerencia@ejemplo.com")

    # Conexiones
    wf.connect_nodes(trigger, mysql)
    wf.connect_nodes(mysql, code)
    wf.connect_nodes(code, gmail)

    # Guardar
    wf.save("n8n_generator/examples/database_to_email.json")
    print("\n")
    wf.print_configuration_notes()


def ejemplo_4_api_completa():
    """
    Ejemplo 4: Flujo completo con API externa
    Casos de uso: Integraciones de servicios, automatización de procesos
    """
    wf = N8nWorkflowGenerator(
        name="Webhook → API → Notificación",
        description="Recibe datos, consulta API externa y notifica resultado"
    )

    # Nodos
    webhook = wf.add_webhook_trigger("Recibir Pedido", path="nuevo-pedido", method="POST")

    set1 = wf.add_set_node("Preparar Datos API", {
        "pedido_id": "{{ $json.body.id }}",
        "cliente": "{{ $json.body.cliente }}",
        "total": "{{ $json.body.total }}"
    })

    http = wf.add_http_request("Validar con API",
                              url="https://api-validacion.ejemplo.com/pedidos",
                              method="POST",
                              authentication="genericCredentialType")

    if_node = wf.add_if_node("¿Validación OK?", conditions=[{
        "id": "check_status",
        "leftValue": "={{ $json.status }}",
        "rightValue": "success",
        "operator": {
            "type": "string",
            "operation": "equals"
        }
    }])

    sheets_ok = wf.add_google_sheets_node("Guardar Pedido OK",
                                          operation="append",
                                          spreadsheet_id="ABC123_ID_SHEETS")

    slack_error = wf.add_slack_node("Notificar Error",
                                    channel="#errores",
                                    message="❌ Error validando pedido {{ $json.body.id }}")

    # Conexiones
    wf.connect_nodes(webhook, set1)
    wf.connect_nodes(set1, http)
    wf.connect_nodes(http, if_node)
    wf.connect_nodes(if_node, sheets_ok, source_output=0)    # TRUE
    wf.connect_nodes(if_node, slack_error, source_output=1)  # FALSE

    # Guardar
    wf.save("n8n_generator/examples/api_workflow_complete.json")
    print("\n")
    wf.print_configuration_notes()


def ejemplo_5_multiples_apis():
    """
    Ejemplo 5: Orquestación de múltiples APIs
    Casos de uso: Sincronización entre servicios, ETL
    """
    wf = N8nWorkflowGenerator(
        name="Sincronización Multi-API",
        description="Obtiene datos de API 1, procesa y envía a API 2 y 3"
    )

    # Nodos
    trigger = wf.add_manual_trigger("Iniciar Sync")

    api1 = wf.add_http_request("Obtener Datos CRM",
                              url="https://crm.ejemplo.com/api/clientes",
                              method="GET")

    code = wf.add_code_node("Transformar Datos", code="""
// Transformar formato de datos
const transformed = items.map(item => ({
  json: {
    id_cliente: item.json.id,
    nombre_completo: `${item.json.nombre} ${item.json.apellido}`,
    email: item.json.email,
    telefono: item.json.phone || 'N/A',
    fecha_actualizacion: new Date().toISOString()
  }
}));

return transformed;
""")

    api2 = wf.add_http_request("Actualizar ERP",
                              url="https://erp.ejemplo.com/api/sync",
                              method="POST")

    sheets = wf.add_google_sheets_node("Backup en Sheets",
                                       operation="append")

    slack = wf.add_slack_node("Notificar Completado",
                             channel="#automatizaciones",
                             message="✅ Sync completado: {{ $json.total_procesados }} registros")

    # Conexiones
    wf.connect_nodes(trigger, api1)
    wf.connect_nodes(api1, code)
    wf.connect_nodes(code, api2)
    wf.connect_nodes(api2, sheets)
    wf.connect_nodes(sheets, slack)

    # Guardar
    wf.save("n8n_generator/examples/multi_api_orchestration.json")
    print("\n")
    wf.print_configuration_notes()


def ejemplo_personalizado():
    """
    Ejemplo de cómo crear un workflow personalizado
    """
    print("\n" + "="*60)
    print("PLANTILLA PARA WORKFLOW PERSONALIZADO")
    print("="*60)

    codigo_ejemplo = """
from workflow_generator import N8nWorkflowGenerator

# 1. Crear el generador
wf = N8nWorkflowGenerator(
    name="Mi Workflow Personalizado",
    description="Descripción de lo que hace"
)

# 2. Añadir nodos según necesites:

# Triggers disponibles:
trigger = wf.add_manual_trigger("Inicio")
# o
webhook = wf.add_webhook_trigger("Mi Webhook", path="mi-path", method="POST")

# Nodos de datos:
set_node = wf.add_set_node("Establecer Valores", {
    "campo1": "valor1",
    "campo2": "{{ $json.dato }}"
})

# HTTP Request:
http = wf.add_http_request("API Request",
                          url="https://api.com/endpoint",
                          method="POST")

# Código personalizado:
code = wf.add_code_node("Procesar", code=\"\"\"
// Tu código JavaScript aquí
return items;
\"\"\")

# Condicional:
if_node = wf.add_if_node("Verificar")

# Integraciones:
gmail = wf.add_gmail_node("Enviar Email")
sheets = wf.add_google_sheets_node("Guardar en Sheets")
slack = wf.add_slack_node("Mensaje Slack", channel="#canal")
mysql = wf.add_mysql_node("Query BD", query="SELECT * FROM tabla")

# 3. Conectar los nodos:
wf.connect_nodes(trigger, set_node)
wf.connect_nodes(set_node, http)
wf.connect_nodes(http, code)
# ... etc

# 4. Guardar y mostrar notas:
wf.save("mi_workflow.json")
wf.print_configuration_notes()
"""

    print(codigo_ejemplo)
    print("="*60)


if __name__ == "__main__":
    print("\n🔧 GENERANDO EJEMPLOS DE WORKFLOWS DE N8N\n")
    print("="*60)

    # Generar todos los ejemplos
    print("\n📌 Ejemplo 1: Webhook → Google Sheets")
    print("-" * 60)
    ejemplo_1_webhook_a_google_sheets()

    print("\n\n📌 Ejemplo 2: Procesamiento Condicional")
    print("-" * 60)
    ejemplo_2_procesamiento_condicional()

    print("\n\n📌 Ejemplo 3: Base de Datos → Email")
    print("-" * 60)
    ejemplo_3_integracion_base_de_datos()

    print("\n\n📌 Ejemplo 4: Workflow API Completo")
    print("-" * 60)
    ejemplo_4_api_completa()

    print("\n\n📌 Ejemplo 5: Orquestación Multi-API")
    print("-" * 60)
    ejemplo_5_multiples_apis()

    print("\n\n📌 Plantilla para workflows personalizados")
    ejemplo_personalizado()

    print("\n\n✅ ¡Todos los ejemplos generados correctamente!")
    print("\n📁 Los archivos JSON están en: n8n_generator/examples/")
    print("\n💡 Importa estos archivos en n8n y configura los placeholders")
