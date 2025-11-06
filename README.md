# 🔍 Sistema de Validacion de Patrones con Regex y AFD

## Proyecto de Lenguajes Formales

### 📋 Informacion del Proyecto

**Asignatura:** Lenguajes Formales  
**Tema:** Busqueda y Validacion de Patrones en Textos y Formularios Interactivos  
**Tecnologias:** Python, Streamlit, Expresiones Regulares (AFD)  
**Repositorio:** [github.com/sebastianagudelom/proyecto-lenguajes-formales](https://github.com/sebastianagudelom/proyecto-lenguajes-formales)

---

## 🎯 Objetivos

### Objetivo General
- Detectar y validar patrones dentro de textos mediante expresiones regulares compiladas como automatas finitos deterministas (AFD)
- Verificar la entrada de datos en interfaces interactivas con validacion en tiempo real, asegurando que cumplan con criterios lexicos, sintacticos y semanticos previamente definidos

### Resultados de Aprendizaje

**R.A.1:** Utilizar los componentes, procedimientos y caracteristicas de los analisis lexicos y sintacticos, aplicandolos de manera practica en ejercicios que forman parte del proceso de creacion de software.

**R.A.2:** Identificar los componentes clave de la teoria de lenguajes formales con el proposito de analizar situaciones que posibiliten su diseño, empleando metodos y tecnicas para desarrollar habilidades de integracion.

**R.A.3:** Aplicar elementos conceptuales de teoria de lenguajes formales para favorecer la interaccion humano-computador mediante la construccion de soluciones que mejoren la productividad.

---

## 🚀 Instalacion y Ejecucion

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (para clonar el repositorio)

### Instalacion desde GitHub

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/sebastianagudelom/proyecto-lenguajes-formales.git
   cd proyecto-lenguajes-formales
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # En Mac/Linux
   # .venv\Scripts\activate   # En Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

### Ejecucion

**Version modular (RECOMENDADA):**
```bash
streamlit run app.py
```

**Version monolitica (alternativa de referencia):**
```bash
streamlit run ProyectoStreamlit.py
```

La aplicacion se abrira automaticamente en tu navegador en `http://localhost:8501`

> **Nota:** Se recomienda usar `app.py` ya que utiliza la arquitectura modular con mejor organizacion del codigo.

---

## 📚 Estructura del Proyecto

```
proyecto-lenguajes-formales/
├── app.py                          # 🚀 Punto de entrada principal (modular)
├── src/                            # 📦 Codigo fuente organizado en modulos
│   ├── __init__.py
│   ├── patterns/                   # Definicion y escaneo de patrones
│   │   ├── __init__.py
│   │   ├── pattern_definitions.py # Expresiones regulares y teoria (sin tildes)
│   │   └── pattern_scanner.py     # Analisis lexico de textos
│   ├── validators/                 # Validacion de campos
│   │   ├── __init__.py
│   │   └── field_validator.py     # Validacion multinivel (lexico, sintactico, semantico)
│   ├── utils/                      # Utilidades generales
│   │   ├── __init__.py
│   │   └── file_utils.py          # Procesamiento de archivos (PDF, TXT)
│   └── ui/                         # Componentes de interfaz
│       ├── __init__.py
│       ├── scanner_ui.py          # Interfaz del escaner con boton de analisis
│       ├── validator_ui.py        # Interfaz del validador con validacion en tiempo real
│       ├── documentation_ui.py    # Interfaz de documentacion teorica
│       └── sidebar_ui.py          # Componentes del sidebar
├── texto_prueba.txt                # Archivo de ejemplo para pruebas
├── requirements.txt                # Dependencias del proyecto
├── .gitignore                      # Archivos ignorados por Git
└── README.md                       # Este archivo

# No incluidos en el repositorio (generados localmente):
└── .venv/                          # Entorno virtual (ignorado por Git)
```

### 🎯 Ventajas de la Arquitectura Modular

**Separacion de Responsabilidades:**
- `patterns/`: Logica de patrones y analisis lexico con teoria de lenguajes formales
- `validators/`: Logica de validacion multinivel
- `utils/`: Funciones de utilidad (extraccion de texto, archivos)
- `ui/`: Componentes de interfaz (separados por funcionalidad)

**Beneficios:**
- ✅ Codigo mas mantenible y escalable
- ✅ Facilita pruebas unitarias
- ✅ Reutilizacion de componentes
- ✅ Claridad en la organizacion
- ✅ Demuestra mejores practicas de programacion
- ✅ Ideal para trabajo colaborativo con Git

---

## 🔧 Funcionalidades

### 1. 📄 Escaner de Texto (Analisis Lexico)

**Funcion:** Identifica y extrae todos los tokens (patrones) presentes en un texto mediante AFD compilados desde expresiones regulares.

**Caracteristicas:**
- Analisis de texto directo (copiar y pegar)
- Carga de archivos (.txt, .csv, .pdf)
- Boton "Analizar archivo" para procesar archivos cargados
- Extraccion automatica de patrones
- Exportacion de resultados a CSV
- Vista previa de archivos PDF antes del analisis

**Patrones detectados:**
- ✉️ Correos electronicos
- 🔒 Contraseñas seguras (8+ caracteres, mayusculas, minusculas, digitos, especiales)
- 🌐 URLs (http/https/ftp)
- 📞 Telefonos colombianos (fijo y movil)
- 📅 Fechas (dd/mm/yyyy con validacion semantica)
- 🆔 Cedulas colombianas (7-10 digitos, rechaza patrones como 0000000 y 1234567)
- 📮 Codigos postales (6 digitos)
- 🚗 Placas de vehiculos (solo carros: AAA123)

### 2. 🧩 Validador de Formulario (Validacion en Tiempo Real)

**Funcion:** Valida instantaneamente la estructura y validez de datos ingresados conforme el usuario completa cada campo.

**Caracteristicas de UX:**
- ✅ Campos vacios con placeholders (ejemplos en gris)
- ✅ Validacion inmediata al completar cada campo
- ✅ Feedback visual instantaneo (✅ verde / ❌ rojo)
- ✅ Mensajes descriptivos de error
- ✅ Boton "Generar reporte completo" para resumen final

**Niveles de validacion:**
1. **Lexico:** Verifica caracteres permitidos y alfabeto valido
2. **Sintactico:** Comprueba estructura del patron mediante AFD
3. **Semantico:** Valida coherencia logica (fechas reales, cedulas validas)

**Campos validados:**
- Correo electronico
- Contraseña segura (con requisitos estrictos)
- URL
- Telefono colombiano
- Fecha (con validacion de dias validos por mes)
- Cedula colombiana (7-10 digitos)
- Codigo postal (6 digitos)
- Placa de vehiculo (formato carro)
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
- Telefonos con y sin prefijo internacional
- Fechas validas (incluyendo años bisiestos)
- Cedulas de diferentes longitudes (7-10 digitos)
- Placas de carros (AAA123)
- Contraseñas seguras con todos los requisitos

### Casos Fallidos (❌)
- Correos sin @ o sin dominio
- URLs sin protocolo
- Telefonos con longitud incorrecta
- Fechas inexistentes (31/02, 29/02 en años no bisiestos)
- Cedulas triviales (0000000, 1234567)
- Placas con formato incorrecto
- Contraseñas debiles (menos de 8 caracteres, sin mayusculas, etc.)

---

## 📖 Marco Teorico

### Expresiones Regulares como Analizadores Lexicos

Cada expresion regular en este proyecto actua como un **analizador lexico** que:
- Define un **alfabeto** de caracteres permitidos
- Especifica una **gramatica regular** (Tipo 3 de Chomsky)
- Se compila en un **Automata Finito Deterministico (AFD)**
- Reconoce **tokens** especificos en el texto de entrada

### Ejemplo: Analisis de un Correo Electronico

**Expresion regular:** `[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}`

**Descomposicion:**
- **Alfabeto Σ:** {a-z, A-Z, 0-9, @, ., _, %, +, -}
- **Estructura:** usuario@dominio.extension
- **Gramatica:**
  ```
  EMAIL → USUARIO @ DOMINIO . EXTENSION
  USUARIO → (letra | digito | simbolo)+
  DOMINIO → (letra | digito | guion | punto)+
  EXTENSION → letra{2,}
  ```

**AFD conceptual:**
1. Estado inicial → lee usuario
2. Encuentra @ → transicion a leer dominio
3. Lee dominio → busca punto
4. Encuentra punto → lee extension
5. Extension valida → estado de aceptacion

### Validacion Multinivel

El sistema implementa tres niveles de validacion:

1. **Lexico:** Verifica que solo se usen caracteres del alfabeto permitido
2. **Sintactico:** Comprueba que la estructura siga el patron del AFD compilado
3. **Semantico:** Valida coherencia logica (fechas reales, cedulas no triviales)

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

### 5. Cedula (Colombia)
```regex
\b(?!0{7,10})(?!1234567)\d{7,10}\b
```
**Reconoce:** 7-10 digitos (excluye secuencias triviales como 0000000 y 1234567)  
**Ejemplos validos:** `12345678`, `1032456789`

### 6. Contraseña Segura
```regex
^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$
```
**Reconoce:** Minimo 8 caracteres con mayuscula, minuscula, digito y caracter especial  
**Ejemplos validos:** `Abcd1234!`, `Password123@`

### 7. Codigo Postal
```regex
\b\d{6}\b
```
**Reconoce:** Exactamente 6 digitos  
**Ejemplos validos:** `110011`, `050001`

### 8. Placa de Vehiculo (Colombia - Solo Carros)
```regex
\b[A-Z]{3}[ -]?\d{3}\b
```
**Reconoce:** AAA123 (formato de carros solamente)  
**Ejemplos validos:** `ABC123`, `XYZ-789`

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

## 🤝 Colaboracion

### Como Contribuir

Este proyecto esta configurado para trabajo colaborativo con Git y GitHub.

**Para colaboradores:**

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/sebastianagudelom/proyecto-lenguajes-formales.git
   cd proyecto-lenguajes-formales
   ```

2. **Crea una rama para tus cambios:**
   ```bash
   git checkout -b feature/nueva-funcionalidad
   ```

3. **Haz tus cambios y commit:**
   ```bash
   git add .
   git commit -m "Descripcion de los cambios"
   ```

4. **Sube tus cambios:**
   ```bash
   git push origin feature/nueva-funcionalidad
   ```

5. **Crea un Pull Request en GitHub**

### Buenas Practicas

- Haz `git pull` antes de comenzar a trabajar
- Usa mensajes de commit descriptivos
- Prueba tu codigo antes de hacer push
- Comunicate con tu equipo sobre cambios importantes

---

## 📞 Soporte y Contacto

Para preguntas sobre el proyecto, consulta la seccion de Documentacion dentro de la aplicacion.

**Repositorio:** [github.com/sebastianagudelom/proyecto-lenguajes-formales](https://github.com/sebastianagudelom/proyecto-lenguajes-formales)

---

## 📄 Licencia

Proyecto academico para la asignatura de Lenguajes Formales - Universidad del Quindio

---

## 🏆 Conclusiones

Este proyecto demuestra la aplicacion practica de conceptos fundamentales de **Lenguajes Formales**:

1. **Expresiones regulares** como herramientas de analisis lexico
2. **Automatas finitos deterministicos (AFD)** para reconocimiento de patrones
3. **Gramaticas regulares** para especificacion formal de lenguajes
4. **Validacion multinivel** (lexica, sintactica, semantica)
5. **Integracion** en una aplicacion web interactiva con validacion en tiempo real
6. **Arquitectura modular** para facilitar mantenimiento y colaboracion

El sistema cumple con todos los requisitos del proyecto y demuestra competencia en los resultados de aprendizaje establecidos (R.A.1, R.A.2, R.A.3).

### Mejoras Implementadas

- ✅ Validacion en tiempo real con feedback instantaneo
- ✅ Campos con placeholders (ejemplos visuales)
- ✅ Contraseñas seguras con validacion estricta
- ✅ Cedulas de 7-10 digitos con validacion semantica
- ✅ Codigos postales de 6 digitos
- ✅ Solo placas de carros (formato AAA123)
- ✅ Boton de analisis para archivos cargados
- ✅ Arquitectura modular para trabajo colaborativo
- ✅ Documentacion sin tildes con formato mejorado (\n, \t)
- ✅ Repositorio en GitHub para colaboracion
