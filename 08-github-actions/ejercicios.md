# Parte 8 · Ejercicios

*Tema 4 · Automatización con GitHub Actions y cierre del tema*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Conectar los tests que escribiste en el Tema 3 con GitHub para que se ejecuten solos, ver un fallo y su arreglo, y cerrar el tema.


Antes de empezar: en tu repositorio, `main` debe estar **actualizado** (`git switch main` y `git pull`) y los tests deben dar `OK` en local.

## Ejercicio 8.1 · Crea el workflow

1. En VS Code, crea la carpeta **`.github`** y dentro la carpeta **`workflows`**, y dentro el archivo **`tests.yml`** con el contenido de los apuntes. Respeta la **sangría**.
2. Haz commit y súbelo:

```bash
git add .github/workflows/tests.yml
git commit -m "Añade workflow de tests con GitHub Actions"
git push
```

3. En GitHub, abre la pestaña **Actions**. Verás la ejecución. Cuando termine debe salir ✅.

## Ejercicio 8.2 · Provoca un fallo y arréglalo

1. Crea una rama:

```bash
git switch -c rompe-tests
```

2. En `nomina.py`, cambia `neto = neto + 50` por `neto = neto + 5` y guarda.
3. Ejecuta los tests en local: deben fallar **6** (los de las familias con hijos). Haz commit y sube la rama:

```bash
git commit -am "Cambia la ayuda familiar a 5 (prueba de fallo)"
git push -u origin rompe-tests
```

4. En GitHub, pulsa **Compare & pull request** y crea el PR hacia `main` (título: `Prueba: tests rotos`). Espera unos segundos: en el PR aparecerá una ❌ en los *checks*. **Haz una captura**. Entra en **Details** y localiza qué tests han fallado.
5. Arréglalo en local (vuelve a poner `+ 50`), haz commit y `git push`. El PR se actualiza y debe pasar a ✅. **Haz otra captura**.
6. Fusiona el PR (**Merge pull request**).
7. Vuelve a tu carpeta: `git switch main` y `git pull`.

## Ejercicio 8.3 · La insignia

1. Añade al principio de tu `README.md` (justo debajo del título) la insignia, cambiando `TU-USUARIO` por el tuyo:

```markdown
![Tests](https://github.com/TU-USUARIO/nomina-git/actions/workflows/tests.yml/badge.svg)
```

2. Commit (`Añade insignia de tests al README`) y `git push`.
3. Comprueba en GitHub que se ve la insignia con "passing".

## Ejercicio 8.4 · Autoevaluación final

Completa sin mirar los apuntes. Después, corrígete con la chuleta.

| Quiero... | Comando |
|---|---|
| Convertir una carpeta en repositorio | |
| Ver qué archivos han cambiado | |
| Guardar los cambios preparados con un mensaje | |
| Ver el historial en una línea por commit | |
| Descartar los cambios de un archivo | |
| Anular un commit ya hecho de forma segura | |
| Subir mis commits a GitHub | |
| Crear una rama y cambiarme a ella | |
| Fusionar la rama `docstring` en la actual | |
| Cancelar una fusión con conflicto | |

## Ejercicio 8.5 · Pregunta

Explica con tus palabras qué ventaja tiene, para un equipo, que los tests se ejecuten automáticamente en cada Pull Request.

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> 1. La URL de tu repositorio con la insignia visible.
> 2. Las **dos capturas** del PR (la ❌ y la ✅) o las URL de ambas ejecuciones en **Actions**.
> 3. La tabla del ejercicio 8.4 rellena.
> 4. La respuesta del ejercicio 8.5.


---
[← Anterior](../07-issues-pull-requests/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Entrega final →](../entrega-final.md)
