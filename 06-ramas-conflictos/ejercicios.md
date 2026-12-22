# Parte 6 · Ejercicios

*Tema 4 · Ramas y conflictos*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Trabajar con ramas en `nomina-git`: una fusión sencilla, un conflicto provocado a propósito y algunos comandos útiles de ramas.


Antes de empezar, comprueba que estás en `main`, sin cambios pendientes y con todo subido: `git status` debe decir *working tree clean* y *up to date with 'origin/main'*. Si no, haz `git pull` y/o `git push`.

## Ejercicio 6.1 · Tu primera rama (fusión por avance rápido)

1. Crea la rama y entra en ella:

```bash
git switch -c mejora-readme
```

2. Añade al final de `README.md` una sección `## Ramas` con una frase sobre para qué sirven las ramas. Guarda.
3. Haz commit: `Añade sección Ramas al README`.
4. Vuelve a `main` y abre `README.md`: la sección **no está** (está solo en la otra rama).

```bash
git switch main
```

5. Fusiona y borra la rama:

```bash
git merge mejora-readme
git branch -d mejora-readme
```

Git debe decir **Fast-forward**. Mira `git log --oneline`.

## Ejercicio 6.2 · Un conflicto

Vas a provocar un conflicto tocando **la misma zona** en dos ramas.

1. Crea la rama `docstring`:

```bash
git switch -c docstring
```

2. En `nomina.py`, **justo debajo** de la línea `def calcular_nomina(...)`, añade esta línea con 4 espacios de sangría:

```python
    """Devuelve el sueldo neto mensual."""
```

3. Guarda, ejecuta los tests (`OK`) y haz commit: `Añade docstring a calcular_nomina`.
4. Vuelve a `main` (`git switch main`). **En `main`**, justo debajo de la misma línea `def`, añade:

```python
    # Calcula el sueldo neto de un trabajador
```

5. Guarda y haz commit: `Añade comentario a calcular_nomina`.
6. Fusiona la otra rama:

```bash
git merge docstring
```

7. ¡Conflicto! Resuélvelo siguiendo los pasos de los apuntes. El resultado final debe quedar **con las dos líneas** (primero el docstring y después el comentario), sin marcas:

```python
def calcular_nomina(horas, tarifa, tiene_hijos):
    """Devuelve el sueldo neto mensual."""
    # Calcula el sueldo neto de un trabajador
    if horas <= 160:
```

8. Ejecuta los tests (`OK`), después:

```bash
git add nomina.py
git commit -m "Fusiona la rama docstring"
git log --oneline --graph
```

Debe verse el **dibujo del árbol** con la bifurcación y el commit de fusión.

9. Sube todo: `git push`.

## Ejercicio 6.3 · Más comandos de ramas

1. Crea una rama a partir de un commit antiguo (usa el hash de un commit de `git log --oneline`, por ejemplo el de hace 2 commits):

```bash
git branch prueba HEAD~2
git branch
```

2. Compara `main` con esa rama:

```bash
git diff main prueba --stat
```

3. Renómbrala y bórrala:

```bash
git branch -m prueba prueba2
git branch -D prueba2
```

## Ejercicio 6.4 · Sube una rama a GitHub

1. Crea la rama `nueva-funcion`, añade en `README.md` una línea cualquiera y haz commit.
2. Súbela:

```bash
git push -u origin nueva-funcion
```

3. En GitHub, despliega el selector de ramas y comprueba que existe. Vuelve a `main` en local (`git switch main`).

## Ejercicio 6.5 · Preguntas

1. En el ejercicio 6.1 la fusión fue *fast-forward* y en el 6.2 no. ¿Por qué?
2. ¿Qué significan las marcas `<<<<<<< HEAD`, `=======` y `>>>>>>> docstring`?
3. Si en el paso 7 hubieras decidido que no quieres fusionar, ¿qué comando usarías?
4. ¿Por qué es buena idea ejecutar los tests después de resolver un conflicto?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> 1. La salida de `git log --oneline --graph` (con la fusión visible).
> 2. Una **captura** del archivo `nomina.py` con las marcas de conflicto **antes** de resolverlo (hazla en el paso 7).
> 3. La URL de tu repositorio (se debe ver la rama `nueva-funcion`).
> 4. Las respuestas del ejercicio 6.5.


---
[← Anterior](../05-github-remoto/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../07-issues-pull-requests/ejercicios.md)
