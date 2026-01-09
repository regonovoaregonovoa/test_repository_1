# test_repository_1

Repositorio de prueba para desarrollo y experimentación.

## Requisitos Previos

- Git instalado en tu sistema
- Acceso al repositorio (credenciales configuradas si es privado)

## Cómo Levantar el Repositorio

### 1. Clonar el Repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd test_repository_1
```

### 2. Verificar el Estado

```bash
# Ver el estado actual del repositorio
git status

# Ver las ramas disponibles
git branch -a

# Ver el historial de commits
git log --oneline
```

### 3. Configuración Inicial

Si es la primera vez que trabajas con este repositorio, configura tu información de usuario:

```bash
git config user.name "Tu Nombre"
git config user.email "tu.email@ejemplo.com"
```

### 4. Trabajar con Ramas

```bash
# Crear una nueva rama
git checkout -b nombre-de-tu-rama

# Cambiar entre ramas
git checkout nombre-de-rama

# Ver todas las ramas
git branch -a
```

### 5. Hacer Cambios

```bash
# Añadir archivos al staging
git add .

# Crear un commit
git commit -m "Descripción de tus cambios"

# Subir cambios al repositorio remoto
git push -u origin nombre-de-tu-rama
```

## Estructura del Proyecto

```
test_repository_1/
├── .git/           # Directorio de control de versiones Git
└── README.md       # Este archivo
```

## Comandos Útiles

```bash
# Actualizar tu repositorio local con los cambios remotos
git pull origin main

# Ver diferencias antes de hacer commit
git diff

# Ver el estado de los archivos
git status

# Deshacer cambios no confirmados
git checkout -- nombre-archivo
```

## Contribuir

1. Crea una rama para tu característica (`git checkout -b feature/nueva-caracteristica`)
2. Haz commit de tus cambios (`git commit -m 'Añadir nueva característica'`)
3. Sube tu rama (`git push -u origin feature/nueva-caracteristica`)
4. Abre un Pull Request

## Solución de Problemas

### El comando git no es reconocido
Asegúrate de tener Git instalado. Descárgalo desde [git-scm.com](https://git-scm.com/)

### Problemas de autenticación
Configura tus credenciales o usa un token de acceso personal si el repositorio requiere autenticación.

### Conflictos al hacer pull
```bash
# Resolver conflictos manualmente y luego:
git add .
git commit -m "Resolver conflictos"
```

## Licencia

Este es un repositorio de prueba.
