# Bitácora de Cambios — ROE DuPont Interactivo

Registro cronológico de cambios, decisiones y aprendizajes del proyecto.  
Formato: **fecha** · **cambio** · **aprendizaje**.

---

## Configuración del entorno

| Fecha | Descripción del cambio | Aprendizaje asociado |
|-------|------------------------|----------------------|
| 2026-07-27 | Se creó el entorno virtual (`.venv`) y se instalaron dependencias (`streamlit`, `numpy`, `pandas`, `plotly`). | El comando `python -m venv .venv` falló inicialmente porque Windows tenía activo el alias de la Microsoft Store en lugar de Python real. |
| 2026-07-27 | Se resolvió la activación del entorno en PowerShell (`Activate.ps1`). | El error *"ejecución de scripts deshabilitada"* no es un problema del venv, sino de la política de PowerShell. Solución: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| 2026-07-27 | Se corrigió la estructura del repositorio tras un `git clone` dentro de una carpeta con el mismo nombre (`roe_dupont/roe_dupont`). | `git pull` falla con *"not a git repository"* si se ejecuta en la carpeta padre que no contiene `.git`. Verificar con `Get-ChildItem -Force` antes de operar con Git. |
| 2026-07-27 | Se adoptó `python -m streamlit run app.py` como forma estándar de ejecutar la app. | `streamlit.exe` puede devolver *"Acceso denegado"* por antivirus o permisos en Windows. Invocar Streamlit como módulo de Python evita el ejecutable bloqueado. |

---

## Funcionalidad 1 — Cálculo de ratios financieros básicos

| Fecha | Descripción del cambio | Aprendizaje asociado |
|-------|------------------------|----------------------|
| 2026-07-27 | Implementación inicial en `app.py`: cuatro sliders (Utilidad Neta, Ventas, Activos Promedio, Patrimonio Promedio), cálculo de margen neto, rotación de activos, apalancamiento y ROE, con métricas en pantalla. | Separar funciones de cálculo (`calcular_margen_neto`, etc.) facilita reutilizarlas en funcionalidades posteriores sin duplicar lógica. |
| 2026-07-27 | Se agregó verificación directa del ROE (`Utilidad Neta ÷ Patrimonio`) junto al ROE por DuPont. | Mostrar ambas formas refuerza la identidad contable y sirve como control de coherencia pedagógico. |
| 2026-07-27 | Ajustes de interfaz: se mantuvo el título principal, se añadió el expander *"Qué es el modelo Dupont"*, se eliminó el gráfico de barras 2D de comparación y se formatearon los valores del sidebar con separador de miles. | Streamlit no admite comas en el `format` nativo del thumb del slider (`$%d`). El separador de miles debe mostrarse en la etiqueta del slider, no en el control mismo. |
| 2026-07-27 | Commit en rama `feature/ratios-dupont` e integración a `dev`. | Trabajar por ramas por funcionalidad mantiene el historial legible y permite revisar cada sprint de forma independiente. |

---

## Funcionalidad 2 — Visualización 3D del Prisma ROE

| Fecha | Descripción del cambio | Aprendizaje asociado |
|-------|------------------------|----------------------|
| 2026-07-27 | Se implementó el prisma 3D con Plotly (`Mesh3d` + aristas): eje X = Margen Neto, eje Y = Rotación, eje Z = Apalancamiento; volumen ≈ ROE. Actualización dinámica con los sliders. | Usar valores reales en los ejes preserva la identidad geométrica `ROE = margen × rotación × apalancamiento`. Normalizar a [0, 1] mejoraría la forma visual, pero rompería esa correspondencia directa. |
| 2026-07-27 | Se añadieron etiquetas explicativas en ejes, hover en el vértice del prisma y expander *"Cómo interpretar el prisma"*. | En visualizaciones 3D pedagógicas, el contexto textual (fórmulas en ejes y leyendas) es tan importante como la figura. |
| 2026-07-27 | Se agregó un panel lateral con las métricas (Margen, Rotación, Apalancamiento y ROE) junto al gráfico 3D. | Al rotar el prisma, el usuario pierde referencia numérica; repetir los valores al lado derecho mejora la lectura sin volver a subir en la página. |
| 2026-07-27 | Consulta en modo **Ask** sobre normalizar ejes entre 0 y 1. | El modo Ask es útil para decisiones de diseño sin modificar código: permite evaluar trade-offs (legibilidad vs. fidelidad matemática) antes de implementar. |
| 2026-07-27 | Commit en rama `feature/prisma-3d`. | El prisma con escalas distintas por eje puede verse dominado por el apalancamiento; es comportamiento esperado, no un error de cálculo. |

---

## Funcionalidad 3 — Estados Financieros Simplificados

| Fecha | Descripción del cambio | Aprendizaje asociado |
|-------|------------------------|----------------------|
| 2026-07-27 | Implementación inicial: dos columnas con Estado de Resultados (izquierda) y Balance General (derecha), conectados a los inputs de la Funcionalidad 1. | Gasto y Deuda se derivan de identidades contables (`Ventas − Utilidad`, `Activos − Patrimonio`), no de sliders adicionales. Esto mantiene coherencia entre las tres funcionalidades. |
| 2026-07-27 | **Estado de Resultados:** primera versión con dos columnas verticales (Ventas vs. Gastos + Utilidad apilados). | La igualdad contable se entiende mejor cuando las barras comparadas tienen la misma altura total; el diseño importa tanto como los números. |
| 2026-07-27 | **Balance General:** gráfico apilado con Activos (columna única) frente a Deuda + Patrimonio (apilados). | El patrón "total = suma de partes" es reutilizable entre ER y balance; conviene funciones separadas (`crear_estado_resultados`, `crear_balance_general`). |
| 2026-07-27 | Rediseño del Estado de Resultados según referencia visual (`imagenes/f3-modelo-referencia.jpeg`): diseño horizontal con Ventas arriba y Utilidad Neta + Gasto abajo. | Cuando el modo Agente no captura bien la intención visual, aportar una imagen de referencia acelera la corrección. Una captura del resultado actual + el croquis deseado reduce iteraciones. |
| 2026-07-27 | Se añadieron avisos cuando Utilidad > Ventas o Patrimonio > Activos (valores que rompen las identidades con montos no negativos). | Validar escenarios extremos en la UI evita interpretaciones erróneas sin bloquear la exploración pedagógica. |
| 2026-07-27 | Commit en rama `feature/estado-balance`. | La Funcionalidad 3 complementa el análisis DuPont con contexto contable; no reemplaza los cálculos de la Funcionalidad 1. |

---

## Documentación y mantenimiento

| Fecha | Descripción del cambio | Aprendizaje asociado |
|-------|------------------------|----------------------|
| 2026-07-28 | Creación de `bitacora_cambios.md` en rama `documentacion-limpieza`. | Documentar cambios y aprendizajes al cerrar cada sprint facilita la incorporación de nuevos miembros y deja trazabilidad de decisiones de diseño. |
| 2026-07-28 | Limpieza del repositorio: eliminación de `__pycache__/`, carpeta `imagenes/` (referencias de diseño no usadas por la app) y creación de `.gitignore`. | El proyecto tiene un único archivo Python (`app.py`); no hay módulos locales ni imports entre ficheros `.py`. Las imágenes de referencia no se cargan en tiempo de ejecución. |
| 2026-07-28 | Aclaración pedagógica: `.gitignore` excluye `.venv/`, pero el entorno virtual **sigue siendo la forma correcta** de trabajar en local. | Versionar `.venv` es una mala práctica (peso, dependencias del SO). Lo que se versiona es `requirements.txt`; cada persona regenera su `.venv` localmente. |
| 2026-07-28 | Merge de documentación y limpieza hacia la línea principal de trabajo. | Separar *feature* → *documentación* → *merge* deja un historial claro: primero se entrega valor, después se limpia y documenta. |
| 2026-07-28 | Creación de `README.md` completo en rama `read_me` (descripción, características, requisitos, instalación, uso, estructura, interpretación pedagógica, nota educativa). | El README es la puerta de entrada del repositorio: debe permitir a un visitante instalar y entender el proyecto sin leer la bitácora completa. La bitácora guarda el *cómo y por qué*; el README guarda el *qué y cómo empezar*. |
| 2026-07-28 | Actualización de `bitacora_cambios.md` para reflejar README, `.venv` vs Git y estructura vigente. | Mantener la bitácora al día evita que el log quede desfasado respecto al repositorio visible. |
| 2026-07-28 | Traslado de `requirements.txt` de `documentos/` a la raíz del proyecto (rama `fix/deploy-requirements`). | Streamlit Cloud busca dependencias en la raíz del repo; sin ese archivo, el despliegue falla con `ModuleNotFoundError: No module named 'plotly'`. `app.py` no importa rutas locales, por lo que el cambio no afecta la lógica de la aplicación. |

---

## Resumen de aprendizajes transversales

1. **Modo Ask vs. modo Agente:** Usar Ask para diagnóstico (entorno, Git, políticas de PowerShell, decisiones de diseño) y Agente para implementación. Si el Agente no interpreta bien una tarea visual, volver a Ask con imágenes de referencia antes de pedir otro cambio de código.

2. **Entorno Windows:** Verificar Python real (`where.exe python`), reiniciar terminal tras instalar Python, y preferir `python -m streamlit` sobre ejecutables directos.

3. **Streamlit:** Los sliders tienen limitaciones de formato; las etiquetas dinámicas y los `st.metric` compensan esa restricción.

4. **Plotly 3D:** Mantener valores reales en el prisma DuPont prioriza la enseñanza del producto de factores sobre la estética simétrica del gráfico.

5. **Diseño pedagógico:** Cada funcionalidad construye sobre la anterior (inputs → ratios → prisma → estados financieros) sin duplicar entradas de usuario.

6. **`.venv` y Git:** Usar entorno virtual en local; no subirlo al repositorio. Declarar dependencias en `requirements.txt`.

7. **Documentación en capas:** `README.md` (onboarding), `funcionalidades_proyecto.md` (alcance), `bitacora_cambios.md` (decisiones y aprendizajes).

8. **Despliegue en Streamlit Cloud:** `requirements.txt` debe estar en la raíz del repositorio, no en subcarpetas.

---

## Estructura actual del proyecto

```
roe_dupont/
├── app.py                              # Aplicación principal (Funcionalidades 1, 2 y 3)
├── requirements.txt                    # Dependencias autorizadas
├── README.md                           # Guía de instalación, uso e interpretación
├── bitacora_cambios.md                 # Este archivo (log de cambios y aprendizajes)
├── .gitignore                          # Exclusiones (.venv, caché, IDE)
├── documentos/
│   └── funcionalidades_proyecto.md     # Especificación por sprint
└── .cursor/rules/
    └── reglas-proyecto-roe-dupont.mdc  # Reglas del entorno de desarrollo
```

**Ejecución:** `python -m streamlit run app.py` (con `.venv` activo).

**Instalación de dependencias:** `pip install -r requirements.txt`
