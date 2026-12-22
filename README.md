# Tema 4 · Control de versiones con Git y GitHub

*Entornos de Desarrollo (0487) · 1º DAM · IES Torre del Rey*

> [!NOTE]
> **🎯 De qué va este tema**
>
> Vas a aprender a **llevar el historial de un proyecto con Git** y a **trabajar en equipo con GitHub**: la herramienta que usa prácticamente toda empresa de desarrollo. Para ello usarás el proyecto `nomina` del Tema 3: cada arreglo y cada mejora quedará guardado en un historial real que subirás a tu cuenta de GitHub.


## Qué serás capaz de hacer al terminar

1. Explicar qué es el control de versiones y la diferencia entre **Git** y **GitHub**.
2. Crear y mantener un repositorio local: `init`, `add`, `commit`, `log`, `.gitignore`.
3. Deshacer cambios con seguridad: `restore`, `amend`, `revert`.
4. Conectar tu repositorio con GitHub y sincronizarlo: `push`, `pull`, `clone`.
5. Trabajar con **ramas** y resolver un **conflicto** de fusión.
6. Colaborar con **issues** y **Pull Requests**, y revisar el código de un compañero.
7. Ejecutar tus tests automáticamente con **GitHub Actions**.

## Qué necesitas

- Un ordenador con **Git**, **VS Code** y **Python** instalados (instalamos Git en la parte 2).
- Una cuenta de **GitHub** (la creamos en la parte 1).
- Los archivos `nomina.py` y `test_nomina.py` (los tienes en Moodle y en la carpeta [`material`](material/)).

## Cómo está organizado

El tema tiene **8 partes**. Cada parte tiene **dos páginas**: unos **apuntes** y unos **ejercicios**.

| Parte | Contenido | Qué entregas |
|---|---|---|
| 1 | ¿Qué es el control de versiones? Git y GitHub | URL de tu perfil + respuestas |
| 2 | Instalación y configuración de Git | Salidas de los comandos |
| 3 | Flujo local: `init`, `add`, `commit` | `git log` con 5 commits |
| 4 | Deshacer cambios y `.gitignore` | `git log` con 9 commits |
| 5 | GitHub: el repositorio remoto | URL del repositorio |
| 6 | Ramas y conflictos | `git log --graph` + capturas |
| 7 | Colaboración: Issues y Pull Requests | URL del issue y de los PR |
| 8 | GitHub Actions y cierre | Capturas del workflow |
| **Final** | **Tu repositorio completo** | **URL del repositorio** |

## Índice de partes

| Parte | Tema | Páginas |
|---|---|---|
| 1 | ¿Qué es el control de versiones? Git y GitHub | [Apuntes](01-git-y-github/apuntes.md) · [Ejercicios](01-git-y-github/ejercicios.md) |
| 2 | Instalación y configuración de Git | [Apuntes](02-instalacion-git/apuntes.md) · [Ejercicios](02-instalacion-git/ejercicios.md) |
| 3 | Flujo de trabajo local: init, add y commit | [Apuntes](03-init-add-commit/apuntes.md) · [Ejercicios](03-init-add-commit/ejercicios.md) |
| 4 | Deshacer cambios y el archivo .gitignore | [Apuntes](04-deshacer-gitignore/apuntes.md) · [Ejercicios](04-deshacer-gitignore/ejercicios.md) |
| 5 | GitHub: el repositorio remoto | [Apuntes](05-github-remoto/apuntes.md) · [Ejercicios](05-github-remoto/ejercicios.md) |
| 6 | Ramas y conflictos | [Apuntes](06-ramas-conflictos/apuntes.md) · [Ejercicios](06-ramas-conflictos/ejercicios.md) |
| 7 | Colaboración: Issues y Pull Requests | [Apuntes](07-issues-pull-requests/apuntes.md) · [Ejercicios](07-issues-pull-requests/ejercicios.md) |
| 8 | Automatización con GitHub Actions y cierre del tema | [Apuntes](08-github-actions/apuntes.md) · [Ejercicios](08-github-actions/ejercicios.md) |
| Final | Tu repositorio completo | [Entrega final](entrega-final.md) |

## Cómo trabajar cada parte

1. **Lee los apuntes** y prueba los comandos tal y como los ves.
2. Haz los **ejercicios en orden**. Cada ejercicio parte del resultado del anterior.
3. **Entrega** en Moodle lo que se pide al final de los ejercicios.

> [!WARNING]
> **Este tema es acumulativo**
>
> Trabajas siempre sobre **el mismo repositorio** (`nomina-git`). Si te saltas una parte, la siguiente no te saldrá igual. Si te atascas, **pregunta** antes de seguir.


## Cinco consejos para no perderte

- Escribe `git status` **muy a menudo**. Te dice dónde estás y qué hacer.
- **Lee los mensajes** que te da Git: casi siempre explican qué pasa y cómo arreglarlo.
- Haz **commits pequeños**, con un mensaje claro.
- Los errores son normales y casi todos tienen arreglo. **No borres la carpeta** para empezar de cero sin preguntar.
- Nunca subas contraseñas ni tokens a un repositorio.

## Evaluación

La nota del tema se obtiene de **tu repositorio `nomina-git`** (ver *Entrega final*), con una rúbrica de 5 criterios sobre 10 puntos: repositorio y commits, remoto y README, ramas, colaboración y automatización.
