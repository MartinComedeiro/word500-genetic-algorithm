Resolviendo Word500 mediante algoritmos genéticos
====================================================

## Contexto

...

## Instalación y Configuración

### Requisitos Previos
- Python ≥ 3.11
- [uv](https://github.com/astral-sh/uv) (gestor de paquetes de Python)

### Instalación

1. Clonar el repositorio:
```bash
git clone ...
cd ...
```

2. Crear y activar un entorno virtual con uv:
```bash
python -m pip install uv

uv venv

source .venv/bin/activate  # En Linux/MacOS
# o
.venv\Scripts\activate     # En Windows
```

3. Instalar las dependencias:
```bash
uv sync
```

4. (Opcional) Instalar dependencias de desarrollo:
```bash
uv sync --group lint
```

### Dependencias Principales
#### Produccción:
- matplotlib >= 3.10.1
#### Desarrollo:
- ruff ≥ 0.10.0
- pytest >= 8.3.5

### Uso

`uv run ...`

o

`python3 ...`

## Implementación
...

## Resultados

### Función fitness de los individuos /cromosomas por generación.

...


### Rank wheel para la selección de individuos que pasan a la siguiente generación

...

### Elitismo en la selección de individuos que pasan a la siguiente generación

...

