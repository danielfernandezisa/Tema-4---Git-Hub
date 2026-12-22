# Parte 4 · Ejercicios

*Tema 4 · Deshacer cambios y el archivo .gitignore*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Sobre el repositorio `nomina-git` de la parte anterior, vas a practicar los distintos tipos de "deshacer" y a crear el `.gitignore`. Trabaja **en orden** y haz `git status` entre pasos.


## Ejercicio 4.1 · El archivo `.gitignore`

1. Ejecuta los tests y mira `git status`: aparecerá `__pycache__/` como sin seguimiento.
2. Crea el archivo **`.gitignore`** (en VS Code: *Nuevo archivo*, nombre `.gitignore`) con este contenido:

```
# Python
__pycache__/
*.pyc
.venv/

# Secretos
.env
```

3. Comprueba con `git status` que `__pycache__/` **ya no aparece**.
4. Haz commit: `Añade .gitignore`.

## Ejercicio 4.2 · Descartar cambios con `restore`

1. En `nomina.py`, cambia `retencion = 20` por `retencion = 99` y guarda.
2. Ejecuta los tests. Deben fallar **4** tests.
3. Vuelve a la versión guardada con `git restore nomina.py`.
4. Ejecuta los tests: deben dar `OK`.

## Ejercicio 4.3 · Preparar y deshacer la preparación

1. Añade un comentario cualquiera al principio de `nomina.py`.
2. `git add nomina.py` y `git status` (aparece como preparado).
3. `git restore --staged nomina.py` y `git status` (vuelve a "modificado, no preparado").
4. Descarta el cambio con `git restore nomina.py`.

## Ejercicio 4.4 · Corregir un commit con `amend`

1. Crea un archivo `notas.txt` con una línea de texto (por ejemplo, "Apuntes del proyecto").
2. `git add notas.txt` y haz commit con **un mensaje con una errata a propósito**: `Añde notas`.
3. Corrígelo: `git commit --amend -m "Añade notas"`.
4. Comprueba con `git log --oneline` que solo hay **un** commit de notas con el mensaje bien escrito.

## Ejercicio 4.5 · Anular un commit con `revert`

1. En `nomina.py`, cambia `retencion = 10` por `retencion = 30`.
2. Haz commit: `Cambia retención al 30 %`.
3. Ejecuta los tests: deben fallar **6**.
4. Anula ese commit: `git revert HEAD --no-edit`.
5. Ejecuta los tests: deben dar `OK`.
6. Mira `git log --oneline`. Debe haber **9 commits** en total: los 5 de la parte 3, `.gitignore`, `notas`, el cambio al 30 % y el revert.

## Ejercicio 4.6 · Preguntas

1. En el ejercicio 4.5, ¿por qué siguen apareciendo en el historial tanto el commit "Cambia retención al 30 %" como el revert? ¿Qué ventaja tiene eso?
2. ¿Qué diferencia hay entre el ejercicio 4.2 (`restore`) y el 4.5 (`revert`)? ¿Cuándo usarías cada uno?
3. Imagina que has hecho `git add .` y se ha colado un archivo `claves.txt` con contraseñas. ¿Qué comando usarías para sacarlo del área de preparación? ¿Qué añadirías al `.gitignore`?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> 1. La salida de `git log --oneline` (9 commits).
> 2. El contenido de tu `.gitignore`.
> 3. Las respuestas del ejercicio 4.6.


---
[← Anterior](../03-init-add-commit/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../05-github-remoto/ejercicios.md)
