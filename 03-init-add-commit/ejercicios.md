# Parte 3 · Ejercicios

*Tema 4 · Flujo de trabajo local: init, add y commit*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Vas a empezar el historial del proyecto **`nomina`** (el mismo del examen del Tema 3). Cada arreglo de los errores será **un commit**, así tendrás un historial real.


## Material

Descarga de Moodle (o de la carpeta [`material`](../material/)) los dos archivos y colócalos en la carpeta `nomina-git`:

- `nomina.py` (con los errores del examen)
- `test_nomina.py` (los tests)

## Ejercicio 3.1 · Crea el repositorio

En la terminal, dentro de `nomina-git`:

```bash
git init
git status
```

Fíjate en que `nomina.py` y `test_nomina.py` aparecen como **sin seguimiento** (*untracked*).

## Ejercicio 3.2 · Cinco commits

Sigue este guion **en orden**. En cada paso, antes de hacer el commit, ejecuta `git status` y (si has cambiado código) `git diff`.

| Commit | Qué haces | Mensaje sugerido | Resultado de `python -m unittest` |
|---|---|---|---|
| 1 | `git add nomina.py` | `Añade nomina.py con la función calcular_nomina` | (aún no hay tests) |
| 2 | `git add test_nomina.py` | `Añade test_nomina.py` | `FAILED (failures=10)` |
| 3 | En `nomina.py` cambia `extra = horas - 161` por `extra = horas - 160` | `Corrige las horas extra (160 en vez de 161)` | `FAILED (failures=7)` |
| 4 | Cambia `if bruto > 2000:` por `if bruto >= 2000:` | `Corrige el límite de la retención del 20 %` | `FAILED (failures=6)` |
| 5 | Cambia `neto = neto + 5` por `neto = neto + 50` | `Corrige la ayuda familiar (50 euros)` | `OK` |

Pasos para los commits 3, 4 y 5 (los de cambiar código):

```bash
# 1. edita y guarda nomina.py
git diff                              # mira el cambio
python -m unittest                    # (en Windows también: py -m unittest)
git commit -am "Corrige las horas extra (160 en vez de 161)"
```

> [!NOTE]
> **Pistas**
>
> - El número de tests que fallan debe **coincidir** con la columna de la derecha. Si no coincide, revisa que has hecho exactamente un cambio por commit.
> - En el commit 2 es normal que fallen tests: el código tiene errores. Estás guardando el estado real del proyecto.


## Ejercicio 3.3 · Mira el historial

```bash
git log --oneline
git log
git show HEAD~2
```

`git show HEAD~2` te enseña el commit número 3 (dos commits antes del último). Localiza el `-` y el `+` del cambio.

Si tu rama se llama `master`, renómbrala con `git branch -M main`.

## Ejercicio 3.4 · Preguntas

1. Cuando haces `git add nomina.py`, ¿en qué zona está el archivo? ¿Y después de `git commit`?
2. Modifica `nomina.py` (por ejemplo, añade un comentario) **sin** hacer `git add`. ¿Qué dice `git status`? Después deshaz el cambio como puedas (lo veremos en la siguiente parte, no pasa nada si aún no sabes).
3. Si ejecutas los tests, aparece una carpeta `__pycache__` y `git status` la muestra como "sin seguimiento". ¿Crees que deberíamos subirla al historial? ¿Por qué?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> 1. La salida de `git log --oneline` (deben verse **5 commits**).
> 2. La salida de `python -m unittest` del estado final (`OK`).
> 3. La salida de `git show HEAD~2` (el commit 3).
> 4. Las respuestas del ejercicio 3.4.


---
[← Anterior](../02-instalacion-git/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../04-deshacer-gitignore/ejercicios.md)
