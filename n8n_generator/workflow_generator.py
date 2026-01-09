#!/usr/bin/env python3
"""
n8n Workflow Generator
Genera workflows de n8n en formato JSON con placeholders para credenciales
y notas de configuración.
"""

import json
import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime


class N8nWorkflowGenerator:
    """Generador de workflows de n8n con soporte para múltiples nodos."""

    def __init__(self, name: str, description: str = ""):
        """
        Inicializa el generador de workflow.

        Args:
            name: Nombre del workflow
            description: Descripción del workflow
        """
        self.name = name
        self.description = description
        self.nodes = []
        self.connections = {}
        self.node_counter = 0
        self.position_x = 250
        self.position_y = 300

    def _get_next_position(self) -> tuple:
        """Calcula la siguiente posición para un nodo."""
        pos = (self.position_x, self.position_y)
        self.position_x += 220  # Espaciado horizontal entre nodos
        return pos

    def _create_base_node(self, node_type: str, name: str, type_version: int = 1) -> Dict[str, Any]:
        """Crea la estructura base de un nodo."""
        pos_x, pos_y = self._get_next_position()
        node_name = f"{name} {self.node_counter}" if self.node_counter > 0 else name
        self.node_counter += 1

        return {
            "parameters": {},
            "name": node_name,
            "type": node_type,
            "typeVersion": type_version,
            "position": [pos_x, pos_y],
            "id": str(uuid.uuid4())
        }

    def add_manual_trigger(self, name: str = "Inicio Manual") -> str:
        """
        Añade un nodo de trigger manual.

        Returns:
            El nombre del nodo creado
        """
        node = self._create_base_node("n8n-nodes-base.manualTrigger", name, 1)
        node["parameters"] = {}
        self.nodes.append(node)
        return node["name"]

    def add_webhook_trigger(self, name: str = "Webhook",
                           path: str = "WEBHOOK_PATH_PLACEHOLDER",
                           method: str = "POST") -> str:
        """
        Añade un nodo de webhook trigger.

        Args:
            name: Nombre del nodo
            path: Path del webhook (usar placeholder)
            method: Método HTTP (GET, POST, etc.)

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - WEBHOOK_PATH_PLACEHOLDER: Reemplazar con el path deseado (ej: 'mi-webhook')
            - El webhook estará disponible en: https://tu-dominio/webhook/WEBHOOK_PATH_PLACEHOLDER
        """
        node = self._create_base_node("n8n-nodes-base.webhook", name, 1)
        node["parameters"] = {
            "path": path,
            "httpMethod": method,
            "responseMode": "onReceived",
            "options": {}
        }
        node["webhookId"] = str(uuid.uuid4())
        self.nodes.append(node)
        return node["name"]

    def add_http_request(self, name: str = "HTTP Request",
                        url: str = "URL_PLACEHOLDER",
                        method: str = "GET",
                        authentication: str = "none") -> str:
        """
        Añade un nodo de petición HTTP.

        Args:
            name: Nombre del nodo
            url: URL de la petición
            method: Método HTTP
            authentication: Tipo de autenticación

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - URL_PLACEHOLDER: Reemplazar con la URL de destino
            - Para autenticación, configurar credenciales en n8n
        """
        node = self._create_base_node("n8n-nodes-base.httpRequest", name, 4.1)
        node["parameters"] = {
            "method": method,
            "url": url,
            "authentication": authentication,
            "options": {}
        }

        if authentication != "none":
            node["credentials"] = {
                "httpBasicAuth": {
                    "id": "CREDENTIAL_ID_PLACEHOLDER",
                    "name": "CREDENTIAL_NAME_PLACEHOLDER"
                }
            }

        self.nodes.append(node)
        return node["name"]

    def add_set_node(self, name: str = "Set",
                    values: Optional[Dict[str, str]] = None) -> str:
        """
        Añade un nodo Set para establecer valores.

        Args:
            name: Nombre del nodo
            values: Diccionario de valores a establecer

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - Los valores pueden usar expresiones de n8n: {{ $json.campo }}
        """
        if values is None:
            values = {"ejemplo": "{{ $json.valor }}"}

        node = self._create_base_node("n8n-nodes-base.set", name, 3.2)

        assignments = []
        for key, value in values.items():
            assignments.append({
                "id": str(uuid.uuid4()),
                "name": key,
                "value": value,
                "type": "string"
            })

        node["parameters"] = {
            "mode": "manual",
            "assignments": {
                "assignments": assignments
            },
            "options": {}
        }

        self.nodes.append(node)
        return node["name"]

    def add_code_node(self, name: str = "Code",
                     code: str = "// Escribe tu código aquí\nreturn items;") -> str:
        """
        Añade un nodo de código JavaScript.

        Args:
            name: Nombre del nodo
            code: Código JavaScript a ejecutar

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - El código tiene acceso a: items, $input, $node, etc.
            - Debe retornar un array de items
        """
        node = self._create_base_node("n8n-nodes-base.code", name, 2)
        node["parameters"] = {
            "mode": "runOnceForAllItems",
            "jsCode": code
        }
        self.nodes.append(node)
        return node["name"]

    def add_if_node(self, name: str = "IF",
                   conditions: Optional[List[Dict]] = None) -> str:
        """
        Añade un nodo condicional IF.

        Args:
            name: Nombre del nodo
            conditions: Lista de condiciones

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - Configurar las condiciones según tu lógica
            - Salida 'true' para cuando se cumple la condición
            - Salida 'false' para cuando no se cumple
        """
        if conditions is None:
            conditions = [{
                "id": str(uuid.uuid4()),
                "leftValue": "={{ $json.campo }}",
                "rightValue": "VALOR_PLACEHOLDER",
                "operator": {
                    "type": "string",
                    "operation": "equals"
                }
            }]

        node = self._create_base_node("n8n-nodes-base.if", name, 2)
        node["parameters"] = {
            "conditions": {
                "conditions": conditions
            },
            "options": {}
        }
        self.nodes.append(node)
        return node["name"]

    def add_gmail_node(self, name: str = "Gmail",
                      operation: str = "send",
                      to_email: str = "EMAIL_PLACEHOLDER") -> str:
        """
        Añade un nodo de Gmail.

        Args:
            name: Nombre del nodo
            operation: Operación (send, getAll, etc.)
            to_email: Email de destino

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - CREDENTIAL_GMAIL: Configurar credenciales OAuth2 de Gmail en n8n
            - EMAIL_PLACEHOLDER: Reemplazar con el email de destino
            - Asunto y cuerpo pueden usar expresiones: {{ $json.campo }}
        """
        node = self._create_base_node("n8n-nodes-base.gmail", name, 2.1)
        node["parameters"] = {
            "operation": operation,
            "sendTo": to_email,
            "subject": "SUBJECT_PLACEHOLDER",
            "message": "MESSAGE_PLACEHOLDER"
        }
        node["credentials"] = {
            "gmailOAuth2": {
                "id": "CREDENTIAL_GMAIL_ID",
                "name": "CREDENTIAL_GMAIL_NAME"
            }
        }
        self.nodes.append(node)
        return node["name"]

    def add_google_sheets_node(self, name: str = "Google Sheets",
                              operation: str = "append",
                              spreadsheet_id: str = "SPREADSHEET_ID_PLACEHOLDER") -> str:
        """
        Añade un nodo de Google Sheets.

        Args:
            name: Nombre del nodo
            operation: Operación (append, update, read, etc.)
            spreadsheet_id: ID de la hoja de cálculo

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - CREDENTIAL_GSHEETS: Configurar credenciales OAuth2 de Google en n8n
            - SPREADSHEET_ID_PLACEHOLDER: ID de tu Google Sheet (está en la URL)
            - SHEET_NAME: Nombre de la pestaña (ej: 'Hoja 1')
        """
        node = self._create_base_node("n8n-nodes-base.googleSheets", name, 4)
        node["parameters"] = {
            "operation": operation,
            "documentId": {
                "mode": "id",
                "value": spreadsheet_id
            },
            "sheetName": {
                "mode": "name",
                "value": "SHEET_NAME_PLACEHOLDER"
            },
            "columns": {
                "mappingMode": "autoMapInputData",
                "value": {}
            },
            "options": {}
        }
        node["credentials"] = {
            "googleSheetsOAuth2Api": {
                "id": "CREDENTIAL_GSHEETS_ID",
                "name": "CREDENTIAL_GSHEETS_NAME"
            }
        }
        self.nodes.append(node)
        return node["name"]

    def add_slack_node(self, name: str = "Slack",
                      channel: str = "CHANNEL_PLACEHOLDER",
                      message: str = "MESSAGE_PLACEHOLDER") -> str:
        """
        Añade un nodo de Slack.

        Args:
            name: Nombre del nodo
            channel: Canal de Slack
            message: Mensaje a enviar

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - CREDENTIAL_SLACK: Configurar credenciales OAuth2 de Slack en n8n
            - CHANNEL_PLACEHOLDER: Nombre del canal (ej: '#general')
            - MESSAGE_PLACEHOLDER: Mensaje (puede usar expresiones n8n)
        """
        node = self._create_base_node("n8n-nodes-base.slack", name, 2.1)
        node["parameters"] = {
            "resource": "message",
            "operation": "post",
            "channel": channel,
            "text": message,
            "otherOptions": {}
        }
        node["credentials"] = {
            "slackOAuth2Api": {
                "id": "CREDENTIAL_SLACK_ID",
                "name": "CREDENTIAL_SLACK_NAME"
            }
        }
        self.nodes.append(node)
        return node["name"]

    def add_mysql_node(self, name: str = "MySQL",
                      operation: str = "executeQuery",
                      query: str = "SELECT * FROM table_name") -> str:
        """
        Añade un nodo de MySQL.

        Args:
            name: Nombre del nodo
            operation: Operación a realizar
            query: Query SQL

        Returns:
            El nombre del nodo creado

        Notas de configuración:
            - CREDENTIAL_MYSQL: Configurar credenciales de MySQL en n8n
            - Host, puerto, usuario, contraseña, base de datos
            - Query puede usar expresiones: {{ $json.campo }}
        """
        node = self._create_base_node("n8n-nodes-base.mySql", name, 2.3)
        node["parameters"] = {
            "operation": operation,
            "query": query
        }
        node["credentials"] = {
            "mySql": {
                "id": "CREDENTIAL_MYSQL_ID",
                "name": "CREDENTIAL_MYSQL_NAME"
            }
        }
        self.nodes.append(node)
        return node["name"]

    def connect_nodes(self, source_node: str, target_node: str,
                     source_output: int = 0, target_input: int = 0):
        """
        Conecta dos nodos en el workflow.

        Args:
            source_node: Nombre del nodo origen
            target_node: Nombre del nodo destino
            source_output: Índice de salida del nodo origen
            target_input: Índice de entrada del nodo destino
        """
        if source_node not in self.connections:
            self.connections[source_node] = {}

        output_key = f"main"
        if output_key not in self.connections[source_node]:
            self.connections[source_node][output_key] = [[]]

        # Asegurar que tenemos suficientes arrays de salida
        while len(self.connections[source_node][output_key]) <= source_output:
            self.connections[source_node][output_key].append([])

        self.connections[source_node][output_key][source_output].append({
            "node": target_node,
            "type": "main",
            "index": target_input
        })

    def generate(self) -> Dict[str, Any]:
        """
        Genera el JSON completo del workflow.

        Returns:
            Diccionario con el workflow completo
        """
        workflow = {
            "name": self.name,
            "nodes": self.nodes,
            "connections": self.connections,
            "active": False,
            "settings": {
                "executionOrder": "v1"
            },
            "versionId": str(uuid.uuid4()),
            "meta": {
                "instanceId": str(uuid.uuid4())
            },
            "id": str(uuid.uuid4()),
            "tags": []
        }

        if self.description:
            workflow["description"] = self.description

        return workflow

    def save(self, filename: str, indent: int = 2):
        """
        Guarda el workflow en un archivo JSON.

        Args:
            filename: Nombre del archivo
            indent: Espaciado de indentación
        """
        workflow = self.generate()
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(workflow, f, indent=indent, ensure_ascii=False)
        print(f"✓ Workflow guardado en: {filename}")

    def add_configuration_notes(self) -> str:
        """
        Genera notas de configuración para el workflow.

        Returns:
            String con las notas de configuración
        """
        notes = []
        notes.append("=" * 60)
        notes.append(f"NOTAS DE CONFIGURACIÓN - {self.name}")
        notes.append("=" * 60)
        notes.append("")
        notes.append("Placeholders a reemplazar:")
        notes.append("")

        # Buscar todos los placeholders en el workflow
        workflow_str = json.dumps(self.generate(), indent=2)
        placeholders = set()

        import re
        for match in re.finditer(r'([A-Z_]+_PLACEHOLDER|CREDENTIAL_[A-Z_]+)', workflow_str):
            placeholders.add(match.group(1))

        for idx, placeholder in enumerate(sorted(placeholders), 1):
            notes.append(f"{idx}. {placeholder}")

            # Añadir contexto específico
            if "EMAIL" in placeholder:
                notes.append("   → Dirección de email válida")
            elif "URL" in placeholder:
                notes.append("   → URL completa (ej: https://api.ejemplo.com)")
            elif "CREDENTIAL" in placeholder:
                notes.append("   → Configurar credenciales en n8n primero")
            elif "WEBHOOK_PATH" in placeholder:
                notes.append("   → Path único para el webhook (ej: 'mi-webhook')")
            elif "SPREADSHEET_ID" in placeholder:
                notes.append("   → ID de Google Sheet (está en la URL)")
            elif "SHEET_NAME" in placeholder:
                notes.append("   → Nombre de la pestaña (ej: 'Hoja 1')")
            elif "CHANNEL" in placeholder:
                notes.append("   → Canal de Slack (ej: '#general')")
            elif "MESSAGE" in placeholder:
                notes.append("   → Texto del mensaje")
            elif "SUBJECT" in placeholder:
                notes.append("   → Asunto del email")

            notes.append("")

        notes.append("=" * 60)
        notes.append("Expresiones de n8n disponibles:")
        notes.append("")
        notes.append("  {{ $json.campo }}        - Acceder a datos del item actual")
        notes.append("  {{ $node.Nombre.json }} - Acceder a datos de otro nodo")
        notes.append("  {{ $now }}              - Fecha y hora actual")
        notes.append("  {{ $today }}            - Fecha de hoy")
        notes.append("")
        notes.append("=" * 60)

        return "\n".join(notes)

    def print_configuration_notes(self):
        """Imprime las notas de configuración."""
        print(self.add_configuration_notes())


def create_simple_workflow_example():
    """Ejemplo básico de uso del generador."""
    # Crear workflow
    wf = N8nWorkflowGenerator(
        name="Ejemplo Simple - Webhook a HTTP",
        description="Recibe webhook y hace petición HTTP"
    )

    # Añadir nodos
    webhook = wf.add_webhook_trigger("Recibir Datos", path="mi-webhook", method="POST")
    http = wf.add_http_request("Enviar a API", url="https://api.ejemplo.com/endpoint", method="POST")

    # Conectar nodos
    wf.connect_nodes(webhook, http)

    # Guardar y mostrar notas
    wf.save("ejemplos/simple_workflow.json")
    wf.print_configuration_notes()

    return wf


if __name__ == "__main__":
    print("Generador de Workflows de n8n")
    print("=" * 60)
    print()

    # Crear ejemplo
    create_simple_workflow_example()
