# Parte 8 · Automatización con GitHub Actions y cierre del tema

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Entender qué es la integración continua.
> - Crear un workflow de GitHub Actions que ejecute tus tests automáticamente.
> - Repasar todo el flujo de trabajo del tema.


## 1. Integración continua (CI)

En el Tema 3 aprendiste a escribir **pruebas unitarias**. Pero hay un problema: si no te acuerdas de ejecutarlas, no sirven de nada. Y la frase más famosa de la programación es *"en mi ordenador funciona"*.

La **integración continua** (*Continuous Integration*, CI) soluciona esto: **cada vez que subes código**, un servidor lo descarga y ejecuta las pruebas **de forma automática**. Si algo falla, te enteras enseguida y el resto del equipo también.

**GitHub Actions** es el servicio de GitHub para hacerlo. Se configura con un archivo de texto dentro del repositorio.

## 2. Conceptos

| Concepto | Qué es |
|---|---|
| **Workflow** | Un proceso automático. Se define en un archivo `.yml` dentro de `.github/workflows/` |
| **Evento** (`on`) | Lo que lo dispara: un `push`, un Pull Request... |
| **Job** | Un grupo de pasos que se ejecutan en una máquina |
| **Runner** | La máquina virtual (`ubuntu-latest` = un Linux) que GitHub pone a ejecutar el job |
| **Step** | Cada paso del job: un comando o una acción |
| **Action** (`uses`) | Un bloque ya hecho y reutilizable (por ejemplo, descargar el código) |

## 3. YAML en dos minutos

Los workflows se escriben en **YAML**, un formato de texto. Lo básico:

- La **sangría** (espacios al principio de la línea) **es parte de la sintaxis**. Usa **espacios, nunca tabuladores**, y mantén la misma cantidad en cada nivel (aquí, 2).
- `clave: valor` define un dato.
- Las listas usan un guion al principio de cada elemento: `- elemento`.
- `#` inicia un comentario.

Un error de sangría es el fallo más común.

## 4. Nuestro workflow

Crea el archivo **`.github/workflows/tests.yml`** en la raíz del repositorio (la carpeta `.github` empieza por un punto):

```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m unittest -v
```

Línea a línea:

| Línea | Qué hace |
|---|---|
| `name: Tests` | El nombre que verás en GitHub |
| `on: [push, pull_request]` | Se ejecuta con cada `push` y con cada Pull Request |
| `jobs: test:` | Define un job llamado `test` |
| `runs-on: ubuntu-latest` | Lo ejecuta en una máquina Linux |
| `actions/checkout@v4` | **Descarga el código** de tu repositorio en esa máquina |
| `actions/setup-python@v5` | **Instala Python** (versión 3.12) |
| `run: python -m unittest -v` | **Ejecuta tus tests**, igual que haces tú en local |

Si GitHub te avisa de que alguna versión de una *action* (`@v4`, `@v5`) está desfasada, se actualiza cambiando el número.

## 5. Ver los resultados

Tras un `push`, entra en la pestaña **Actions** de tu repositorio:

- 🟡 Círculo amarillo: en ejecución.
- ✅ Verde: todos los tests pasan.
- ❌ Rojo: algo ha fallado. Entra en la ejecución y despliega el paso `Run python -m unittest -v` para ver **qué test ha fallado** (la misma información que ves en tu terminal).

En un **Pull Request**, los resultados aparecen abajo, en la sección de *checks*, así el revisor sabe **antes de fusionar** si el código rompe algo.

## 6. La insignia (*badge*)

Puedes mostrar el estado de tus tests en el README con una imagen que se actualiza sola:

```markdown
![Tests](https://github.com/TU-USUARIO/nomina-git/actions/workflows/tests.yml/badge.svg)
```

Muestra "passing" en verde cuando los tests pasan y "failing" en rojo cuando fallan.

> [!NOTE]
> **Precio**
>
> Para repositorios públicos GitHub Actions es gratuito. En repositorios privados hay una cuota gratuita mensual limitada.


## 7. Resumen del tema

El flujo de trabajo profesional que has aprendido:

```
  Issue ──► rama ──► commits ──► push ──► Pull Request ──► tests (Actions)
                                                │                │
                                           revisión ◄────────────┘
                                                │
                                              merge ──► main siempre estable
```

### Chuleta de comandos

| Quiero... | Comando |
|---|---|
| Crear un repositorio | `git init` |
| Ver el estado | `git status` |
| Preparar cambios | `git add archivo` / `git add .` |
| Guardar una versión | `git commit -m "mensaje"` |
| Ver el historial | `git log --oneline` |
| Ver qué ha cambiado | `git diff` |
| Descartar cambios de un archivo | `git restore archivo` |
| Anular un commit con seguridad | `git revert <hash>` |
| Conectar con GitHub | `git remote add origin <url>` |
| Subir mis commits | `git push` |
| Traer cambios | `git pull` |
| Descargar un repositorio | `git clone <url>` |
| Crear una rama y entrar | `git switch -c rama` |
| Cambiar de rama | `git switch rama` |
| Fusionar una rama | `git merge rama` |
| Historial en árbol | `git log --oneline --graph --all` |

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué es la integración continua y qué problema resuelve?
> 2. ¿Qué hacen los pasos `actions/checkout` y `actions/setup-python`?
> 3. Tu workflow sale con una ❌. ¿Dónde miras qué ha fallado?
> 4. ¿Por qué es importante la sangría en un archivo YAML?


---
[← Anterior](../07-issues-pull-requests/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Entrega final →](../entrega-final.md)
