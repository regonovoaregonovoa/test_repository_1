# n8n Workflow Generator 🚀

Generador de workflows de n8n en formato JSON con placeholders para credenciales y notas de configuración automáticas.

## 📋 Descripción

Esta herramienta te permite generar workflows de n8n de forma programática usando Python. Incluye:

- ✅ Soporte para los nodos más comunes de n8n
- ✅ Generación automática de placeholders para credenciales
- ✅ Notas de configuración detalladas
- ✅ Ejemplos prácticos listos para usar
- ✅ CLI interactivo para generación rápida
- ✅ API Python completa para personalización avanzada

## 🎯 Casos de Uso

Esta herramienta es útil para:

- **Automatización rápida**: Genera workflows complejos en minutos
- **Plantillas**: Crea plantillas de workflows para tu equipo
- **Documentación**: Los workflows generados incluyen notas de configuración
- **Aprendizaje**: Ejemplos prácticos para entender n8n
- **DevOps**: Genera workflows como código (IaC)

## 🚀 Inicio Rápido

### Instalación

```bash
# Clonar el repositorio
git clone <repository-url>
cd test_repository_1

# Instalar dependencias (opcional, solo usa la librería estándar de Python)
python3 --version  # Requiere Python 3.6+
```

### Uso Básico

#### Opción 1: Usar ejemplos pre-generados

```bash
# Generar todos los ejemplos
python3 n8n_generator/examples.py

# Los archivos JSON estarán en n8n_generator/examples/
# Importa cualquiera en n8n
```

#### Opción 2: CLI Interactivo

```bash
# Modo interactivo guiado
python3 n8n_generator/cli.py

# Ejemplo con parámetros
python3 n8n_generator/cli.py \
  --name "Mi Workflow" \
  --trigger webhook \
  --nodes http:https://api.com:POST set gmail:test@email.com \
  --output mi_workflow.json
```

#### Opción 3: Código Python Personalizado

```python
from n8n_generator.workflow_generator import N8nWorkflowGenerator

# Crear workflow
wf = N8nWorkflowGenerator(
    name="Mi Workflow Personalizado",
    description="Descripción de lo que hace"
)

# Añadir nodos
webhook = wf.add_webhook_trigger("Recibir Datos", path="mi-webhook", method="POST")
http = wf.add_http_request("Llamar API", url="https://api.ejemplo.com/endpoint", method="POST")
sheets = wf.add_google_sheets_node("Guardar Resultados")

# Conectar nodos
wf.connect_nodes(webhook, http)
wf.connect_nodes(http, sheets)

# Guardar
wf.save("mi_workflow.json")
wf.print_configuration_notes()
```

## 📚 Nodos Disponibles

### Triggers

| Nodo | Método | Descripción |
|------|--------|-------------|
| `add_manual_trigger()` | Manual | Trigger manual para ejecutar el workflow |
| `add_webhook_trigger()` | Webhook | Recibe peticiones HTTP |

### Procesamiento de Datos

| Nodo | Método | Descripción |
|------|--------|-------------|
| `add_set_node()` | Set | Establece valores en los datos |
| `add_code_node()` | Code | Ejecuta código JavaScript personalizado |
| `add_if_node()` | IF | Condicional para bifurcación de flujo |

### Integraciones

| Nodo | Método | Descripción |
|------|--------|-------------|
| `add_http_request()` | HTTP Request | Peticiones HTTP a APIs |
| `add_gmail_node()` | Gmail | Enviar/recibir emails |
| `add_google_sheets_node()` | Google Sheets | Leer/escribir en hojas de cálculo |
| `add_slack_node()` | Slack | Enviar mensajes a canales |
| `add_mysql_node()` | MySQL | Consultas a base de datos |

## 📖 Ejemplos Incluidos

### 1. Webhook → Google Sheets
**Archivo**: `examples/webhook_to_sheets.json`

Recibe datos de un formulario web y los guarda en Google Sheets.

```python
# Ver: n8n_generator/examples.py - ejemplo_1_webhook_a_google_sheets()
```

**Casos de uso**:
- Formularios de contacto
- Registro de eventos
- Captura de leads

---

### 2. Procesamiento Condicional
**Archivo**: `examples/conditional_processing.json`

Procesa datos de forma diferente según condiciones (IF/ELSE).

```python
# Ver: n8n_generator/examples.py - ejemplo_2_procesamiento_condicional()
```

**Casos de uso**:
- Filtrado de datos
- Enrutamiento inteligente
- Priorización de tareas

---

### 3. Base de Datos → Email
**Archivo**: `examples/database_to_email.json`

Consulta una base de datos MySQL y envía un reporte por email.

```python
# Ver: n8n_generator/examples.py - ejemplo_3_integracion_base_de_datos()
```

**Casos de uso**:
- Reportes diarios
- Alertas basadas en BD
- Sincronización de datos

---

### 4. Workflow API Completo
**Archivo**: `examples/api_workflow_complete.json`

Flujo completo: Webhook → API externa → Validación → Notificación.

```python
# Ver: n8n_generator/examples.py - ejemplo_4_api_completa()
```

**Casos de uso**:
- Validación de pedidos
- Procesamiento de pagos
- Integraciones complejas

---

### 5. Orquestación Multi-API
**Archivo**: `examples/multi_api_orchestration.json`

Sincroniza datos entre múltiples servicios (CRM → ERP → Backup).

```python
# Ver: n8n_generator/examples.py - ejemplo_5_multiples_apis()
```

**Casos de uso**:
- ETL (Extract, Transform, Load)
- Sincronización de sistemas
- Migración de datos

## 🔧 Guía de Uso Detallada

### Crear un Workflow desde Cero

```python
from n8n_generator.workflow_generator import N8nWorkflowGenerator

# 1. Inicializar el generador
wf = N8nWorkflowGenerator(
    name="Nombre del Workflow",
    description="Descripción opcional"
)

# 2. Añadir un trigger
trigger = wf.add_webhook_trigger(
    name="Mi Webhook",
    path="mi-endpoint",
    method="POST"
)

# 3. Añadir nodos de procesamiento
set_node = wf.add_set_node(
    name="Formatear Datos",
    values={
        "campo1": "{{ $json.body.dato1 }}",
        "campo2": "valor_fijo",
        "timestamp": "{{ $now }}"
    }
)

# 4. Añadir lógica condicional
if_node = wf.add_if_node(
    name="Verificar Condición",
    conditions=[{
        "id": "condition1",
        "leftValue": "={{ $json.campo1 }}",
        "rightValue": "valor_esperado",
        "operator": {
            "type": "string",
            "operation": "equals"
        }
    }]
)

# 5. Añadir acciones
gmail_true = wf.add_gmail_node(
    name="Enviar Email - Cumple",
    to_email="success@ejemplo.com"
)

slack_false = wf.add_slack_node(
    name="Notificar Slack - No Cumple",
    channel="#alertas",
    message="Condición no cumplida: {{ $json.campo1 }}"
)

# 6. Conectar nodos
wf.connect_nodes(trigger, set_node)
wf.connect_nodes(set_node, if_node)
wf.connect_nodes(if_node, gmail_true, source_output=0)   # Salida TRUE
wf.connect_nodes(if_node, slack_false, source_output=1)  # Salida FALSE

# 7. Guardar y ver notas
wf.save("mi_workflow_completo.json")
wf.print_configuration_notes()
```

### Usar Código JavaScript Personalizado

```python
code_node = wf.add_code_node(
    name="Procesar Datos",
    code="""
// Acceder a los items de entrada
const items = $input.all();

// Procesar cada item
const processed = items.map(item => {
  return {
    json: {
      id: item.json.id,
      total: item.json.price * item.json.quantity,
      fecha: new Date().toISOString(),
      // ... más campos
    }
  };
});

// Retornar items procesados
return processed;
"""
)
```

### Expresiones de n8n

Los workflows generados soportan todas las expresiones de n8n:

```python
valores = {
    # Acceder a datos del webhook
    "dato_webhook": "{{ $json.body.campo }}",

    # Acceder a datos de otro nodo
    "dato_nodo_anterior": "{{ $node['Nombre Nodo'].json['campo'] }}",

    # Fecha y hora
    "fecha_actual": "{{ $now }}",
    "fecha_hoy": "{{ $today }}",

    # Operaciones
    "calculo": "={{ $json.precio * $json.cantidad }}",

    # Funciones
    "texto_upper": "={{ $json.texto.toUpperCase() }}",
    "numero_format": "={{ $json.numero.toFixed(2) }}"
}
```

## 📝 Prompt Útil para ChatGPT/Claude

```
Genérame un workflow de n8n (JSON) que:
1. Reciba datos por webhook desde un formulario
2. Valide los datos con código JavaScript
3. Si es válido, guarde en Google Sheets
4. Si no es válido, envíe alerta por Slack

Usa nodos: Webhook, Code, IF, Google Sheets, Slack
Deja placeholders para credenciales y añade notas de configuración.
```

## 🔐 Configuración de Credenciales

Los workflows generados incluyen placeholders para credenciales. Para configurarlas en n8n:

1. **Importar el workflow** en n8n
2. **Identificar placeholders** (marcados como `CREDENTIAL_*_PLACEHOLDER`)
3. **Crear credenciales** en n8n:
   - Gmail: OAuth2 de Google
   - Google Sheets: OAuth2 de Google
   - Slack: OAuth2 de Slack
   - MySQL: Usuario/contraseña
   - HTTP: Según autenticación requerida

4. **Asignar credenciales** a cada nodo
5. **Reemplazar valores** de placeholders con tus datos reales

## 🛠️ Personalización Avanzada

### Añadir Nodos Personalizados

```python
def add_custom_node(self, name: str = "Custom Node") -> str:
    """Añade un nodo personalizado."""
    node = self._create_base_node("n8n-nodes-base.customNode", name, 1)
    node["parameters"] = {
        "custom_param1": "value1",
        "custom_param2": "value2"
    }
    self.nodes.append(node)
    return node["name"]

# Usar el método en la clase N8nWorkflowGenerator
```

### Exportar con Notas Incluidas

```python
wf = N8nWorkflowGenerator("Mi Workflow", "Descripción")
# ... añadir nodos ...

# Guardar workflow
wf.save("workflow.json")

# Guardar notas en archivo separado
notes = wf.add_configuration_notes()
with open("workflow_notes.txt", "w") as f:
    f.write(notes)
```

## 📂 Estructura del Proyecto

```
test_repository_1/
├── README.md                           # Este archivo
├── n8n_generator/
│   ├── workflow_generator.py          # Generador principal
│   ├── cli.py                         # Interfaz de línea de comandos
│   ├── examples.py                    # Ejemplos de uso
│   ├── examples/                      # Workflows de ejemplo
│   │   ├── webhook_to_sheets.json
│   │   ├── conditional_processing.json
│   │   ├── database_to_email.json
│   │   ├── api_workflow_complete.json
│   │   └── multi_api_orchestration.json
│   └── templates/                     # Plantillas (para futuras extensiones)
```

## 🤝 Contribuir

¿Quieres añadir más nodos o funcionalidades?

1. Añade el método en `workflow_generator.py`
2. Crea un ejemplo en `examples.py`
3. Actualiza la documentación

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 🔗 Enlaces Útiles

- [Documentación oficial de n8n](https://docs.n8n.io/)
- [n8n Community](https://community.n8n.io/)
- [Expresiones de n8n](https://docs.n8n.io/code-examples/expressions/)

## 💡 Tips y Mejores Prácticas

1. **Nomenclatura Clara**: Usa nombres descriptivos para tus nodos
2. **Documentación**: Las notas de configuración se generan automáticamente
3. **Placeholders**: Siempre usa placeholders descriptivos (ej: `EMAIL_CLIENTE` mejor que `EMAIL_PLACEHOLDER`)
4. **Validación**: Añade nodos IF para validar datos antes de procesarlos
5. **Logging**: Usa nodos Code para logging y debugging
6. **Modularidad**: Crea workflows pequeños y reutilizables

## ❓ Preguntas Frecuentes

**P: ¿Puedo editar los workflows generados en n8n?**
R: Sí, los workflows son completamente editables en n8n después de importarlos.

**P: ¿Qué versión de n8n se requiere?**
R: Los workflows son compatibles con n8n 0.220.0+

**P: ¿Cómo importo el workflow en n8n?**
R: En n8n: Menu → Import from File → Selecciona el archivo JSON

**P: ¿Los placeholders se pueden dejar sin rellenar?**
R: No, debes reemplazarlos con valores reales para que el workflow funcione.

**P: ¿Puedo usar esto para automatizar la creación de workflows?**
R: Sí, es ideal para generar workflows programáticamente desde plantillas o APIs.

---

**Hecho con ❤️ para la comunidad de n8n**

¿Preguntas o sugerencias? Abre un issue en el repositorio.
