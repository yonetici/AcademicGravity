# AcademicGravity

[English](README.md) · [Türkçe](README.tr.md) · [简体中文](README.zh-CN.md) · **Español** · [Italiano](README.it.md)

**Cinco habilidades de investigación académica para Google Antigravity**

Empieza con una pregunta, un conjunto de registros o un borrador. Puedes resolver una tarea concreta o avanzar hasta la revisión del manuscrito con controles en cada etapa.

[**v1.3.0**](https://github.com/yonetici/AcademicGravity/releases/tag/v1.3.0) · [Verificación](audit/release-v13.md) · [Ejemplos](antigravity/EXAMPLES-PROMPTS.md) · [Cambios](antigravity/CHANGELOG-port.md) · [Contribuir](CONTRIBUTING.md)

| Habilidad|Cuándo usarla |
|---|---|
| `deep-research` | Comparar evidencias, verificar afirmaciones y planificar una revisión sistemática. |
| `sr-screener` | Seleccionar registros según los criterios de elegibilidad y documentar exclusiones. |
| `academic-paper` | Estructurar un artículo, comprobar citas o redactar respuestas a los revisores. |
| `academic-paper-reviewer` | Simular una revisión por pares y comprobar si los cambios responden a cada observación. |
| `academic-pipeline` | Coordinar la investigación, la redacción, la evaluación y la revisión. |

## Elige un paquete

Descarga y descomprime un solo ZIP. El complemento incluye un aviso de inicio de sesión y un control de escritura. Para un solo proyecto puedes usar las habilidades independientes. Ejecuta los comandos del complemento desde el directorio que contiene la carpeta extraída.

### [Complemento · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.3.0/academic-research-skills-plugin-v1.3.0.zip)

```bash
agy plugin validate --strict ./academic-research-skills
agy plugin install ./academic-research-skills
```

### [Habilidades independientes · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.3.0/academic-research-skills-antigravity-v1.3.0.zip)

Desde la raíz del proyecto, sustituye la ruta de ejemplo por la del instalador. Usa `--global` para todos los proyectos.

```bash
bash /path/to/academicgravity/install.sh --workspace
```

## Primera prueba

Abre una sesión y consulta `/skills`. Prueba con este tema ficticio.

> Usa academic-paper para preparar el esquema de una revisión bibliográfica sobre cómo toman apuntes los estudiantes. Antes de redactar, pregúntame qué fuentes tengo.

La primera respuesta debería pedirte las fuentes. Si se activa otra habilidad, indica el nombre y el modo de forma explícita.

## Pruebas realizadas

El paquete superó 172 comprobaciones antes y después de la extracción y la validación estricta de la CLI. Las 58 instrucciones de prueba estáticas cubren 35 modos. Falta medir la precisión del modelo en sesiones reales.

Verifica todas las citas. La simulación no sustituye la revisión humana independiente. Solicita permiso antes de compartir manuscritos confidenciales. El control de escritura puede autorizar operaciones si falla el análisis de los datos.

## Compilación desde el código fuente

En el repositorio clonado necesitas Python 3.13, Git, Bash, zip, unzip y la CLI de Antigravity.

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

## Licencia y atribución

Adaptación de la obra de Cheng-I Wu [academic-research-skills](https://github.com/Imbad0202/academic-research-skills). Se exige atribución. Solo para uso no comercial. [CC BY-NC 4.0](LICENSE) · [NOTICE](NOTICE.md)
