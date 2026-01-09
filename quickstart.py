#!/usr/bin/env python3
"""
🚀 QUICKSTART - n8n Workflow Generator

Este script crea un workflow simple de ejemplo.
Ideal para empezar rápidamente.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'n8n_generator'))

from workflow_generator import N8nWorkflowGenerator


def main():
    print("\n" + "="*60)
    print("🚀 QUICKSTART - Generador de Workflows n8n")
    print("="*60)
    print("\nCreando un workflow de ejemplo simple...\n")

    # Crear el workflow
    wf = N8nWorkflowGenerator(
        name="Quickstart - Webhook to Email",
        description="Ejemplo simple: recibe webhook y envía email"
    )

    # 1. Añadir trigger webhook
    print("📌 Añadiendo trigger webhook...")
    webhook = wf.add_webhook_trigger(
        name="Recibir Datos",
        path="quickstart-webhook",
        method="POST"
    )

    # 2. Añadir nodo para formatear datos
    print("📌 Añadiendo nodo Set...")
    set_node = wf.add_set_node(
        name="Formatear Email",
        values={
            "destinatario": "admin@ejemplo.com",
            "asunto": "Nuevo dato recibido",
            "mensaje": "Se recibió: {{ $json.body.dato }}",
            "fecha": "{{ $now }}"
        }
    )

    # 3. Añadir nodo para enviar email
    print("📌 Añadiendo nodo Gmail...")
    gmail = wf.add_gmail_node(
        name="Enviar Notificación",
        to_email="admin@ejemplo.com"
    )

    # 4. Conectar los nodos
    print("🔗 Conectando nodos...")
    wf.connect_nodes(webhook, set_node)
    wf.connect_nodes(set_node, gmail)

    # 5. Guardar el workflow
    output_file = "quickstart_workflow.json"
    print(f"💾 Guardando workflow en '{output_file}'...")
    wf.save(output_file)

    print("\n" + "="*60)
    print("✅ WORKFLOW CREADO EXITOSAMENTE")
    print("="*60)
    print(f"\n📁 Archivo: {output_file}")
    print("\n📋 Próximos pasos:")
    print("   1. Abre n8n")
    print("   2. Importa el archivo: Menu → Import from File")
    print(f"   3. Selecciona: {output_file}")
    print("   4. Configura los placeholders (ver notas abajo)")
    print("\n" + "="*60)

    # Mostrar notas de configuración
    wf.print_configuration_notes()

    print("\n💡 Tip: Revisa README.md para más ejemplos y documentación completa")
    print("\n")


if __name__ == "__main__":
    main()
