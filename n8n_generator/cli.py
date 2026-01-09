#!/usr/bin/env python3
"""
CLI para generar workflows de n8n de forma interactiva
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from workflow_generator import N8nWorkflowGenerator
import argparse
import json


def cli_generar_workflow():
    """Modo interactivo para generar workflow paso a paso."""
    print("\n" + "="*60)
    print("🔧 GENERADOR INTERACTIVO DE WORKFLOWS N8N")
    print("="*60)

    # Información básica del workflow
    print("\n📝 Información del Workflow:")
    nombre = input("Nombre del workflow: ").strip()
    descripcion = input("Descripción (opcional): ").strip()

    wf = N8nWorkflowGenerator(nombre, descripcion)

    # Trigger
    print("\n🚀 Tipo de Trigger:")
    print("1. Manual")
    print("2. Webhook")
    trigger_tipo = input("Selecciona (1-2): ").strip()

    if trigger_tipo == "1":
        trigger_name = wf.add_manual_trigger()
    else:
        path = input("Path del webhook (ej: 'mi-webhook'): ").strip()
        method = input("Método HTTP (GET/POST) [POST]: ").strip() or "POST"
        trigger_name = wf.add_webhook_trigger(path=path, method=method)

    print(f"✓ Trigger '{trigger_name}' añadido")

    nodos_anteriores = [trigger_name]

    # Añadir nodos
    print("\n📦 Añadir Nodos:")
    while True:
        print("\nNodos disponibles:")
        print("1. HTTP Request")
        print("2. Set (establecer valores)")
        print("3. Code (JavaScript)")
        print("4. IF (condicional)")
        print("5. Gmail")
        print("6. Google Sheets")
        print("7. Slack")
        print("8. MySQL")
        print("0. Terminar y generar")

        opcion = input("\nSelecciona un nodo (0-8): ").strip()

        if opcion == "0":
            break

        nodo_nombre = None

        if opcion == "1":
            url = input("URL: ").strip() or "URL_PLACEHOLDER"
            method = input("Método (GET/POST/PUT/DELETE) [GET]: ").strip() or "GET"
            nodo_nombre = wf.add_http_request(url=url, method=method)

        elif opcion == "2":
            print("Valores a establecer (formato: clave=valor, uno por línea, línea vacía para terminar):")
            valores = {}
            while True:
                linea = input("  ").strip()
                if not linea:
                    break
                if "=" in linea:
                    k, v = linea.split("=", 1)
                    valores[k.strip()] = v.strip()
            if valores:
                nodo_nombre = wf.add_set_node(values=valores)
            else:
                nodo_nombre = wf.add_set_node()

        elif opcion == "3":
            print("Código JavaScript (escribe END en una línea nueva para terminar):")
            lineas_codigo = []
            while True:
                linea = input()
                if linea.strip() == "END":
                    break
                lineas_codigo.append(linea)
            codigo = "\n".join(lineas_codigo) if lineas_codigo else "return items;"
            nodo_nombre = wf.add_code_node(code=codigo)

        elif opcion == "4":
            nodo_nombre = wf.add_if_node()

        elif opcion == "5":
            to_email = input("Email destino: ").strip() or "EMAIL_PLACEHOLDER"
            nodo_nombre = wf.add_gmail_node(to_email=to_email)

        elif opcion == "6":
            spreadsheet_id = input("ID de Google Sheet: ").strip() or "SPREADSHEET_ID_PLACEHOLDER"
            operation = input("Operación (append/update) [append]: ").strip() or "append"
            nodo_nombre = wf.add_google_sheets_node(operation=operation, spreadsheet_id=spreadsheet_id)

        elif opcion == "7":
            channel = input("Canal de Slack (ej: #general): ").strip() or "CHANNEL_PLACEHOLDER"
            message = input("Mensaje: ").strip() or "MESSAGE_PLACEHOLDER"
            nodo_nombre = wf.add_slack_node(channel=channel, message=message)

        elif opcion == "8":
            query = input("Query SQL: ").strip() or "SELECT * FROM table"
            nodo_nombre = wf.add_mysql_node(query=query)

        if nodo_nombre:
            # Conectar con el último nodo
            wf.connect_nodes(nodos_anteriores[-1], nodo_nombre)
            nodos_anteriores.append(nodo_nombre)
            print(f"✓ Nodo '{nodo_nombre}' añadido y conectado")

    # Guardar
    print("\n💾 Guardar Workflow:")
    filename = input("Nombre del archivo [workflow.json]: ").strip() or "workflow.json"
    if not filename.endswith(".json"):
        filename += ".json"

    wf.save(filename)
    print("\n" + "="*60)
    print("✅ WORKFLOW GENERADO EXITOSAMENTE")
    print("="*60)
    wf.print_configuration_notes()


def cli_desde_comandos(args):
    """Genera workflow desde argumentos de línea de comandos."""
    wf = N8nWorkflowGenerator(args.name, args.description or "")

    # Añadir trigger
    if args.trigger == "manual":
        trigger = wf.add_manual_trigger()
    elif args.trigger == "webhook":
        trigger = wf.add_webhook_trigger(
            path=args.webhook_path or "webhook",
            method=args.webhook_method or "POST"
        )

    last_node = trigger

    # Añadir nodos según especificado
    if args.nodes:
        for nodo_spec in args.nodes:
            partes = nodo_spec.split(":")
            tipo_nodo = partes[0]

            if tipo_nodo == "http":
                url = partes[1] if len(partes) > 1 else "URL_PLACEHOLDER"
                method = partes[2] if len(partes) > 2 else "GET"
                new_node = wf.add_http_request(url=url, method=method)

            elif tipo_nodo == "set":
                new_node = wf.add_set_node()

            elif tipo_nodo == "code":
                new_node = wf.add_code_node()

            elif tipo_nodo == "if":
                new_node = wf.add_if_node()

            elif tipo_nodo == "gmail":
                email = partes[1] if len(partes) > 1 else "EMAIL_PLACEHOLDER"
                new_node = wf.add_gmail_node(to_email=email)

            elif tipo_nodo == "sheets":
                sheet_id = partes[1] if len(partes) > 1 else "SPREADSHEET_ID_PLACEHOLDER"
                new_node = wf.add_google_sheets_node(spreadsheet_id=sheet_id)

            elif tipo_nodo == "slack":
                channel = partes[1] if len(partes) > 1 else "CHANNEL_PLACEHOLDER"
                new_node = wf.add_slack_node(channel=channel)

            elif tipo_nodo == "mysql":
                new_node = wf.add_mysql_node()

            else:
                print(f"⚠ Tipo de nodo desconocido: {tipo_nodo}")
                continue

            wf.connect_nodes(last_node, new_node)
            last_node = new_node

    # Guardar
    wf.save(args.output)
    wf.print_configuration_notes()


def main():
    parser = argparse.ArgumentParser(
        description="Generador de workflows de n8n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:

  # Modo interactivo:
  python cli.py

  # Workflow simple desde línea de comandos:
  python cli.py --name "Mi Workflow" --trigger webhook --nodes http:https://api.com:POST set gmail:test@email.com

  # Tipos de nodos disponibles:
  - http:<url>:<method>
  - set
  - code
  - if
  - gmail:<email>
  - sheets:<spreadsheet_id>
  - slack:<channel>
  - mysql

  # Triggers disponibles:
  - manual
  - webhook (requiere --webhook-path)
        """
    )

    parser.add_argument("--name", "-n", help="Nombre del workflow")
    parser.add_argument("--description", "-d", help="Descripción del workflow")
    parser.add_argument("--trigger", "-t", choices=["manual", "webhook"],
                       help="Tipo de trigger")
    parser.add_argument("--webhook-path", help="Path para webhook trigger")
    parser.add_argument("--webhook-method", default="POST", help="Método HTTP para webhook")
    parser.add_argument("--nodes", nargs="+", help="Lista de nodos a añadir")
    parser.add_argument("--output", "-o", default="workflow.json",
                       help="Archivo de salida (default: workflow.json)")

    args = parser.parse_args()

    # Si no se proporcionan argumentos, usar modo interactivo
    if not args.name:
        cli_generar_workflow()
    else:
        if not args.trigger:
            print("❌ Error: Se requiere --trigger cuando se usa --name")
            parser.print_help()
            sys.exit(1)
        cli_desde_comandos(args)


if __name__ == "__main__":
    main()
