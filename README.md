# 🔍 Búsqueda y Validación de Patrones

## Proyecto de Lenguajes Formales

### 📋 Información del Proyecto

**Asignatura:** Lenguajes Formales  
**Tema:** Búsqueda y Validación de Patrones en Textos y Formularios Interactivos  
**Tecnologías:** Python, Streamlit, Expresiones Regulares

---

## 🎯 Objetivos

### Objetivo General
- Detectar y validar patrones dentro de textos mediante expresiones regulares y autómatas
- Verificar la entrada de datos en interfaces interactivas, asegurando que cumplan con criterios sintácticos y estructurales previamente definidos

### Resultados de Aprendizaje

**R.A.1:** Utilizar los componentes, procedimientos y características de los análisis léxicos y sintácticos, aplicándolos de manera práctica en ejercicios que forman parte del proceso de creación de software.

**R.A.2:** Identificar los componentes clave de la teoría de lenguajes formales con el propósito de analizar situaciones que posibiliten su diseño, empleando métodos y técnicas para desarrollar habilidades de integración.

**R.A.3:** Aplicar elementos conceptuales de teoría de lenguajes formales para favorecer la interacción humano-computador mediante la construcción de soluciones que mejoren la productividad.

---

## 🚀 Instalación y Ejecución

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd ProyectoStreamlit
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install streamlit pandas pymupdf
   ```

### Ejecución

**Versión modular (RECOMENDADA):**
```bash
streamlit run app.py
```

**Versión monolítica (alternativa):**
```bash
streamlit run ProyectoStreamlit.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

> **Nota:** Se recomienda usar `app.py` ya que utiliza la arquitectura modular con mejor organización del código.

---

## 📚 Estructura del Proyecto

```
ProyectoStreamlit/
├── app.py                          # 🚀 Punto de entrada principal (NUEVO - modular)
├── ProyectoStreamlit.py            # Versión monolítica (mantenida como referencia)
├── src/                            # 📦 Código fuente organizado en módulos
│   ├── __init__.py
│   ├── patterns/                   # Definición y escaneo de patrones
│   │   ├── __init__.py
│   │   ├── pattern_definitions.py # Expresiones regulares y teoría
│   │   └── pattern_scanner.py     # Análisis léxico de textos
│   ├── validators/                 # Validación de campos
│   │   ├── __init__.py
│   │   └── field_validator.py     # Validación multinivel
│   ├── utils/                      # Utilidades generales
│   │   ├── __init__.py
│   │   └── file_utils.py          # Procesamiento de archivos
│   └── ui/                         # Componentes de interfaz
│       ├── __init__.py
│       ├── scanner_ui.py          # Interfaz del escáner
│       ├── validator_ui.py        # Interfaz del validador
│       ├── documentation_ui.py    # Interfaz de documentación
│       └── sidebar_ui.py          # Componentes del sidebar
├── texto_prueba.txt                # Archivo de ejemplo para pruebas
├── README.md                       # Este archivo
├── MEJORAS_REALIZADAS.md          # Documento de mejoras
└── .venv/                          # Entorno virtual (generado)
```

### 🎯 Ventajas de la Arquitectura Modular

**Separación de Responsabilidades:**
- `patterns/`: Lógica de patrones y análisis léxico
- `validators/`: Lógica de validación
- `utils/`: Funciones de utilidad
- `ui/`: Componentes de interfaz (separados por funcionalidad)

**Beneficios:**
- ✅ Código más mantenible y escalable
- ✅ Facilita pruebas unitarias
- ✅ Reutilización de componentes
- ✅ Claridad en la organización
- ✅ Demuestra mejores prácticas de programación

---

## 🔧 Funcionalidades

### 1. 📄 Escáner de Texto (Análisis Léxico)

**Función:** Identifica y extrae todos los tokens (patrones) presentes en un texto.

**Características:**
- Análisis de texto directo (copiar y pegar)
- Carga de archivos (.txt, .csv, .pdf)
- Extracción automática de patrones
- Exportación de resultados a CSV
- Vista previa de archivos

**Patrones detectados:**
- ✉️ Correos electrónicos
- 🌐 URLs (http/https)
- 📞 Teléfonos colombianos
- 📅 Fechas (dd/mm/yyyy)
- 🆔 Cédulas colombianas
- 📮 Códigos postales
- 🚗 Placas de vehículos

### 2. 🧩 Validador de Formulario

**Función:** Valida en tiempo real la estructura y validez de datos ingresados.

**Niveles de validación:**
1. **Léxico:** Verifica caracteres permitidos
2. **Sintáctico:** Comprueba estructura del patrón
3. **Semántico:** Valida coherencia lógica

**Campos validados:**
- Correo electrónico
- Teléfono (Colombia)
- Fecha (con validación de existencia real)
- Cédula
- Código postal
- Placa de vehículo

### 3. 📘 Documentación Técnica

**Contenido:**
- Marco teórico de Lenguajes Formales
- Explicación de Autómatas Finitos (AFD)
- Gramáticas Regulares
- Especificación técnica de cada patrón
- 33 casos de prueba documentados
- Cumplimiento de rúbrica del proyecto

---

## 🧪 Casos de Prueba

El proyecto incluye **33 casos de prueba** que cubren:

### Casos Exitosos (✅)
- Correos con diferentes formatos válidos
- URLs HTTP y HTTPS
- Teléfonos con y sin prefijo internacional
- Fechas válidas (incluyendo años bisiestos)
- Cédulas de diferentes longitudes
- Placas de autos y motos

### Casos Fallidos (❌)
- Correos sin @ o sin dominio
- URLs sin protocolo
- Teléfonos con longitud incorrecta
- Fechas inexistentes (31/02, 29/02 en años no bisiestos)
- Cédulas triviales (000000, 123456)
- Placas con formato incorrecto

---

## 📖 Marco Teórico

### Expresiones Regulares como Analizadores Léxicos

Cada expresión regular en este proyecto actúa como un **analizador léxico** que:
- Define un **alfabeto** de caracteres permitidos
- Especifica una **gramática regular** (Tipo 3 de Chomsky)
- Se compila en un **Autómata Finito Determinístico (AFD)**
- Reconoce **tokens** específicos en el texto de entrada

### Ejemplo: Análisis de un Correo Electrónico

**Expresión regular:** `[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}`

**Descomposición:**
- **Alfabeto Σ:** {a-z, A-Z, 0-9, @, ., _, %, +, -}
- **Estructura:** usuario@dominio.extensión
- **Gramática:**
  ```
  EMAIL → USUARIO @ DOMINIO . EXTENSION
  USUARIO → (letra | dígito | símbolo)+
  DOMINIO → (letra | dígito | guion | punto)+
  EXTENSION → letra{2,}
  ```

**AFD conceptual:**
1. Estado inicial → lee usuario
2. Encuentra @ → transición a leer dominio
3. Lee dominio → busca punto
4. Encuentra punto → lee extensión
5. Extensión válida → estado de aceptación

---

## 🛠️ Tecnologías y Herramientas

### Lenguajes y Frameworks
- **Python 3.x:** Lenguaje principal
- **Streamlit:** Framework para interfaz web
- **Pandas:** Manipulación de datos
- **PyMuPDF (fitz):** Procesamiento de PDFs

### Módulos de Python Utilizados
- **re:** Motor de expresiones regulares
- **datetime:** Validación semántica de fechas
- **io:** Manejo de streams de datos
- **json:** Estructuración de datos

### Herramientas de Apoyo
- **Regex101** (https://regex101.com): Prueba y depuración de regex
- **VS Code:** Entorno de desarrollo
- **Git:** Control de versiones

---

## 📊 Cumplimiento de Fases del Proyecto

### ✅ Fase 1: Análisis de Requerimientos
- Identificación de 7 patrones principales
- Selección de Streamlit como plataforma web
- Definición de alcance funcional

### ✅ Fase 2: Diseño
- Construcción de 7 expresiones regulares
- Diseño de gramáticas para cada patrón
- Arquitectura de 3 modos de operación
- Flujo de validación multinivel

### ✅ Fase 3: Implementación
- Desarrollo de funciones de análisis léxico
- Sistema de validación automática
- Soporte para múltiples formatos de archivo
- Interfaz interactiva y amigable

### ✅ Fase 4: Pruebas y Casos de Uso
- 33 casos de prueba exhaustivos
- Validación de casos exitosos y fallidos
- Documentación de resultados

### ✅ Fase 5: Documentación
- Explicación técnica detallada
- Marco teórico de lenguajes formales
- Guía de uso completa
- Este archivo README

---

## 📝 Especificación de Patrones

### 1. Correo Electrónico
```regex
(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b
```
**Reconoce:** usuario@dominio.ext  
**Ejemplos válidos:** `user@example.com`, `test.name+tag@sub-domain.co`

### 2. URL
```regex
\bhttps?://[\w\-._~:/?#[\]@!$&'()*+,;=%]+\b
```
**Reconoce:** http(s)://ruta  
**Ejemplos válidos:** `https://www.ejemplo.com`, `http://docs.python.org/path`

### 3. Teléfono (Colombia)
```regex
\b(?:\+57)?[ -]?(3\d{2})[ -]?(\d{3})[ -]?(\d{4})\b
```
**Reconoce:** [+57] 3XX XXX XXXX  
**Ejemplos válidos:** `+57 311 555 7788`, `3201234567`

### 4. Fecha (dd/mm/yyyy)
```regex
\b(0[1-9]|[12]\d|3[01])[\/\-](0[1-9]|1[0-2])[\/\-](\d{4})\b
```
**Reconoce:** DD/MM/YYYY o DD-MM-YYYY  
**Ejemplos válidos:** `15/04/2025`, `29/02/2024`

### 5. Cédula (Colombia)
```regex
\b(?!0{6,10})(?!123456)\d{6,10}\b
```
**Reconoce:** 6-10 dígitos (excluye secuencias triviales)  
**Ejemplos válidos:** `12345678`, `1032456789`

### 6. Código Postal
```regex
\b\d{5}\b
```
**Reconoce:** Exactamente 5 dígitos  
**Ejemplos válidos:** `11001`, `05001`

### 7. Placa de Vehículo (Colombia)
```regex
\b([A-Z]{3}[ -]?\d{3}|[A-Z]{2}[ -]?\d{3}[ -]?[A-Z])\b
```
**Reconoce:** AAA123 (autos) o AA123A (motos)  
**Ejemplos válidos:** `ABC123`, `AB123C`

---

## 🎓 Conceptos de Lenguajes Formales Aplicados

### Alfabetos (Σ)
Conjunto finito de símbolos permitidos en cada patrón

### Gramáticas Regulares
Producciones de Tipo 3 (Chomsky) que generan los lenguajes reconocidos

### Autómatas Finitos Determinísticos (AFD)
Máquinas de estados que procesan la entrada y aceptan cadenas válidas

### Análisis Léxico
Primera fase de procesamiento: tokenización del texto de entrada

### Análisis Sintáctico
Verificación de estructura según la gramática definida

### Validación Semántica
Comprobación de coherencia lógica más allá de la estructura

---

## 🔍 Ejemplos de Uso

### Escáner de Texto
```text
Entrada: "Contacta a juan@ejemplo.com o visita https://ejemplo.com"
Salida:
  - Correos: juan@ejemplo.com
  - URLs: https://ejemplo.com
```

### Validador de Formulario
```text
Entrada: "usuario@test.com"
Validación:
  1. Léxico: ✅ Caracteres válidos
  2. Sintáctico: ✅ Estructura correcta
  3. Semántico: ✅ Dominio válido
Resultado: ✅ VÁLIDO
```

---

## 📞 Soporte y Contacto

Para preguntas sobre el proyecto, consulta la sección de Documentación dentro de la aplicación.

---

## 📄 Licencia

Proyecto académico para la asignatura de Lenguajes Formales - Universidad del Quindío

---

## 🏆 Conclusiones

Este proyecto demuestra la aplicación práctica de conceptos fundamentales de **Lenguajes Formales**:

1. **Expresiones regulares** como herramientas de análisis léxico
2. **Autómatas finitos** para reconocimiento de patrones
3. **Gramáticas regulares** para especificación formal de lenguajes
4. **Validación multinivel** (léxica, sintáctica, semántica)
5. **Integración** en una aplicación web interactiva y funcional

El sistema cumple con todos los requisitos del proyecto y demuestra competencia en los resultados de aprendizaje establecidos (R.A.1, R.A.2, R.A.3).
