# ROE DuPont Interactivo

Aplicación educativa en **Python** para analizar la rentabilidad sobre el patrimonio (**ROE**) mediante el **modelo DuPont**. El usuario ajusta cuatro variables contables y observa, en tiempo real, los ratios financieros, un **prisma 3D** y estados financieros simplificados.

Desarrollada con **Streamlit** y **Plotly**, pensada para clases de análisis financiero y para practicar el desarrollo por sprints con herramientas asistidas por IA.

---

## Descripción general

El modelo DuPont descompone el ROE en tres factores:

| Factor | Fórmula | Qué mide |
|--------|---------|----------|
| **Margen neto** | Utilidad neta ÷ Ventas | Rentabilidad de cada unidad vendida |
| **Rotación de activos** | Ventas ÷ Activos promedio | Eficiencia en el uso de activos |
| **Apalancamiento financiero** | Activos promedio ÷ Patrimonio promedio | Uso de deuda respecto al capital |

La identidad central es:

```text
ROE = Margen neto × Rotación de activos × Apalancamiento financiero
```

También se verifica de forma directa:

```text
ROE = Utilidad neta ÷ Patrimonio promedio
```

La aplicación conecta estas identidades con visualizaciones que facilitan la interpretación gerencial de los resultados.

---

## Características principales

### 1. Cálculo de ratios financieros básicos

- Cuatro *sliders* de entrada: Utilidad neta, Ventas, Activos promedio y Patrimonio promedio.
- Cálculo automático de margen neto, rotación de activos y apalancamiento financiero.
- Despliegue del ROE por DuPont y por la fórmula directa (verificación).
- Panel explicativo: *Qué es el modelo DuPont*.

### 2. Visualización 3D del prisma ROE

- Prisma rectangular cuyas aristas representan los tres factores DuPont.
- El **volumen** del prisma corresponde al ROE (producto de los tres factores).
- Actualización dinámica al mover los *sliders*.
- Panel lateral con los valores numéricos para acompañar la lectura del gráfico.

### 3. Estados financieros simplificados

- **Estado de resultados:** ilustra `Ventas = Utilidad neta + Gasto`.
- **Balance general:** ilustra `Activos = Deuda + Patrimonio`.
- Ambos gráficos se derivan de los mismos inputs (sin variables adicionales).

---

## Requisitos técnicos

| Requisito | Detalle |
|-----------|---------|
| **Python** | 3.10 o superior (probado con 3.14) |
| **Sistema operativo** | Windows, macOS o Linux |
| **Librerías** | `streamlit`, `numpy`, `pandas`, `plotly` |

Las dependencias están listadas en `requirements.txt` (raíz del proyecto). No se utilizan librerías adicionales.

---

## Instalación paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/ccana/roe_dupont.git
cd roe_dupont
```

### 2. Crear y activar un entorno virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la ejecución de scripts:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

La app se abrirá en el navegador (por defecto en `http://localhost:8501`).

> **Nota (Windows):** Si `streamlit run app.py` muestra *Acceso denegado*, use siempre `python -m streamlit run app.py`.

> **Despliegue en Streamlit Cloud:** El archivo `requirements.txt` debe estar en la raíz del repositorio para que la plataforma instale `plotly` y el resto de dependencias automáticamente.

---

## Guía de uso

### Flujo básico

1. En el **panel izquierdo**, ajuste las cuatro variables contables con los *sliders*.
2. En la sección de **ratios**, revise margen, rotación, apalancamiento y ROE.
3. En el **prisma 3D**, gire el gráfico con el mouse y observe cómo cambia el volumen al modificar inputs.
4. En **estados financieros**, compare el Estado de resultados (izquierda) y el Balance general (derecha).

### Ejemplo de valores iniciales

| Variable | Valor sugerido |
|----------|----------------|
| Utilidad neta | $80,000 |
| Ventas | $800,000 |
| Activos promedio | $1,000,000 |
| Patrimonio promedio | $400,000 |

Con estos datos se obtiene, aproximadamente:

- Margen neto = 10 %
- Rotación de activos = 0.80×
- Apalancamiento financiero = 2.50×
- ROE = 20 %

### Experimentos recomendados

- Aumente la utilidad neta (manteniendo ventas) y observe el efecto en el margen y en el ROE.
- Reduzca el patrimonio (manteniendo activos) y observe el aumento del apalancamiento y del volumen del prisma.
- Compare el ROE DuPont con el ROE directo: deben coincidir.

---

## Estructura del proyecto

```text
roe_dupont/
├── app.py                              # Aplicación principal (Streamlit)
├── requirements.txt                    # Dependencias del proyecto
├── README.md                           # Este documento
├── bitacora_cambios.md                 # Registro de cambios y aprendizajes
├── .gitignore                          # Exclusiones (.venv, caché, etc.)
├── documentos/
│   └── funcionalidades_proyecto.md     # Especificación por sprints
└── .cursor/rules/
    └── reglas-proyecto-roe-dupont.mdc  # Reglas del entorno de desarrollo
```

| Archivo | Rol |
|---------|-----|
| `app.py` | Único punto de entrada: cálculos, prisma 3D y estados financieros |
| `requirements.txt` | Lista de paquetes para recrear el entorno (local y Streamlit Cloud) |
| `documentos/funcionalidades_proyecto.md` | Alcance de cada funcionalidad |
| `bitacora_cambios.md` | Log de desarrollo y lecciones aprendidas |

El entorno virtual (`.venv`) se crea localmente y **no** se versiona en Git. Cada usuario lo regenera a partir de `requirements.txt`.

---

## Interpretación de resultados (enfoque pedagógico)

### Lectura de los tres factores

1. **Margen neto alto** → la empresa convierte bien las ventas en utilidad.  
   Riesgo de lectura errónea: un margen alto con pocas ventas puede ocultar baja escala operativa.

2. **Rotación alta** → los activos generan muchas ventas relativas.  
   Típico en negocios de bajo margen y alto volumen.

3. **Apalancamiento alto** → mayor uso de deuda respecto al patrimonio.  
   Puede elevar el ROE, pero también eleva el riesgo financiero.

### Lectura del prisma 3D

- Cada arista es un factor DuPont.
- El volumen del sólido es el producto de las tres aristas → el ROE.
- Si alarga una arista (mejora un factor), el volumen crece.
- Un prisma “alto y delgado” suele indicar apalancamiento numéricamente dominante frente al margen (valores reales, no normalizados).

### Lectura de los estados financieros

- **Estado de resultados:** la fila de Utilidad + Gasto debe igualar el ancho de Ventas.
- **Balance general:** la columna Deuda + Patrimonio debe igualar la altura de Activos.
- Gasto = Ventas − Utilidad neta.  
- Deuda = Activos − Patrimonio.

Estas identidades son **simplificadas** con fines didácticos; no sustituyen estados financieros reales ni auditorías.

### Preguntas guía para el aula

- ¿Qué factor explica más el ROE en el escenario actual?
- Si el ROE sube solo por apalancamiento, ¿es sostenible?
- ¿Cómo se refleja un cambio de ventas en el Estado de resultados y en la rotación?

---

## Licencia y nota educativa

Este proyecto tiene **fines pedagógicos**. Fue diseñado para apoyar el aprendizaje de:

- Análisis financiero con el modelo DuPont.
- Visualización interactiva con Streamlit y Plotly.
- Organización de un proyecto en sprints funcionales.

**No constituye asesoría financiera, contable ni de inversión.** Los resultados son ilustrativos y se basan en supuestos simplificados. Cualquier uso en contextos profesionales debe complementarse con datos, normas y criterio especializado.

Salvo indicación en contrario en el repositorio, el código se ofrece con fines educativos. Si desea reutilizarlo o adaptarlo, revise la licencia del repositorio en GitHub (si aplica) y cite el origen del material.

---

## Créditos

Proyecto **ROE DuPont Interactivo**, desarrollado como ejercicio de análisis financiero con Python y como práctica de desarrollo asistido en **Cursor AI**.

Para historial detallado de decisiones técnicas, consulte [`bitacora_cambios.md`](bitacora_cambios.md).
