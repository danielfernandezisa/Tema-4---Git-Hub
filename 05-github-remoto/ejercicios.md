# Parte 5 · Ejercicios

*Tema 4 · GitHub: el repositorio remoto*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Subir el repositorio `nomina-git` a GitHub, escribir su README y practicar el ciclo `push` / `pull` / `clone`.


## Ejercicio 5.1 · Crea el repositorio en GitHub

1. Crea un repositorio nuevo llamado **`nomina-git`**.
2. Márcalo como **Public** (lo necesitaremos así en la parte 7).
3. **No** marques README, `.gitignore` ni licencia.

## Ejercicio 5.2 · Conecta y sube

En la terminal, dentro de tu carpeta `nomina-git`:

```bash
git remote add origin https://github.com/TU-USUARIO/nomina-git.git
git remote -v
git push -u origin main
```

Si tu rama se llama `master`, antes ejecuta `git branch -M main`.

Comprueba en GitHub que aparecen tus archivos y que la pestaña **Commits** muestra los **9 commits**.

## Ejercicio 5.3 · Escribe el README

Crea un archivo **`README.md`** con, al menos:

1. Un **título** (`#`) y una **descripción** de una o dos frases.
2. Una sección **Reglas de cálculo** con una lista con viñetas (las horas extra, las retenciones y la ayuda familiar).
3. Una sección **Cómo ejecutar los tests** con un bloque de código con `python -m unittest -v`.
4. Una sección **Ejemplos** con una **tabla** de al menos 3 filas (entrada y resultado esperado). Usa resultados de tus tests.
5. Una línea **Autor** con tu nombre.

Luego:

```bash
git add README.md
git commit -m "Añade README"
git push
```

Comprueba en GitHub que el README se ve **formateado** en la página principal.

## Ejercicio 5.4 · Edita desde la web y trae los cambios

1. Asegúrate de que no tienes commits sin subir (`git status` debe decir *Your branch is up to date*).
2. En GitHub, abre `README.md`, pulsa el **lápiz** (editar), añade al final una línea como `Proyecto de Entornos de Desarrollo, 1º DAM.` y haz commit desde la web.
3. En tu terminal, ejecuta `git log --oneline`. Todavía **no** aparece ese commit.
4. Ejecuta `git pull` y vuelve a mirar `git log --oneline`. Ahora sí.

## Ejercicio 5.5 · Clona tu repositorio

1. Sal de tu carpeta (`cd ..`) y clona:

```bash
git clone https://github.com/TU-USUARIO/nomina-git.git nomina-clon
cd nomina-clon
git log --oneline
```

2. Comprueba que el historial es **el mismo** que el del repositorio original.
3. Deja la carpeta `nomina-clon` por si haces el reto. Cuando termines, puedes borrarla (**solo** esa, no la original).

## Reto (opcional) · Un `push` rechazado

1. En `nomina-clon`, crea un archivo `ideas.txt`, haz commit y `git push`.
2. En tu carpeta **original** `nomina-git`, modifica `README.md`, haz commit y `git push`. Git lo **rechazará**.
3. Soluciónalo con `git pull --no-edit` y después `git push`.

## Ejercicio 5.6 · Preguntas

1. ¿Qué diferencia hay entre `git clone` y `git pull`?
2. ¿Qué ocurre si dos personas hacen `push` a la vez a la misma rama?
3. ¿Qué información aparece en la página principal de un repositorio y cuál es la más importante para quien lo visita por primera vez?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> 1. La **URL** de tu repositorio `nomina-git` (público).
> 2. Una captura de la pestaña **Commits** de GitHub.
> 3. Las respuestas del ejercicio 5.6.


---
[← Anterior](../04-deshacer-gitignore/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../06-ramas-conflictos/ejercicios.md)
