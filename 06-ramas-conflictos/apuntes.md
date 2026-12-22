# Parte 6 · Ramas y conflictos

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Entender qué es una rama y para qué se usa.
> - Crear ramas, cambiar entre ellas y fusionarlas.
> - Resolver un conflicto de fusión.


## 1. ¿Qué es una rama?

Una **rama** (*branch*) es una línea de desarrollo independiente. Te permite trabajar en algo nuevo **sin tocar** la versión estable del proyecto.

```
main:        A ── B ── C ───────────── F
                        \           /
mi-rama:                 D ── E ────
```

Cada commit apunta al anterior, y una rama es simplemente **un nombre que señala un commit**. Por eso crear una rama es instantáneo y barato.

La rama principal se llama **`main`**. La regla de oro es que **`main` siempre debe funcionar**: lo nuevo se prueba en otra rama y solo se incorpora cuando está listo.

Para qué sirven las ramas:

- **Desarrollo en paralelo**: dos personas trabajan en cosas distintas a la vez.
- **Aislar funcionalidades**: cada mejora o arreglo va en su rama.
- **Experimentar**: si sale mal, borras la rama y no ha pasado nada.
- **Mantener una versión estable** en `main`.

## 2. Comandos de ramas

| Quiero... | Comando |
|---|---|
| Ver las ramas (la actual lleva `*`) | `git branch` |
| Crear una rama **y moverme a ella** | `git switch -c nombre-rama` |
| Cambiar a otra rama existente | `git switch nombre-rama` |
| Fusionar otra rama en la actual | `git merge nombre-rama` |
| Borrar una rama ya fusionada | `git branch -d nombre-rama` |
| Borrar una rama aunque no esté fusionada | `git branch -D nombre-rama` |
| Crear una rama desde un commit concreto | `git branch nombre-rama <hash>` |
| Renombrar la rama actual | `git branch -m nuevo-nombre` |
| Ver las diferencias entre dos ramas | `git diff rama1 rama2` |
| Ver el historial con forma de árbol | `git log --oneline --graph --all` |
| Subir una rama al remoto | `git push -u origin nombre-rama` |
| Traer los cambios de una rama remota | `git pull origin nombre-rama` |

> [!NOTE]
> **`switch` y `checkout`**
>
> `git switch` es el comando moderno para cambiar de rama. En muchos tutoriales verás `git checkout nombre-rama`, que hace lo mismo (y `git checkout -b nombre-rama` = `git switch -c nombre-rama`). Conviene que reconozcas los dos.


**Nombres de rama:** cortos, en minúsculas y con guiones: `docstring`, `mejora-readme`, `arregla-limite-2000`. Que se entienda qué hace.

**Cuidado con el cambio de rama:** al cambiar de rama, los archivos de tu carpeta cambian para reflejar esa rama. Si tienes cambios sin guardar, haz commit antes (o Git te avisará).

## 3. Fusionar ramas (`merge`)

Para traer el trabajo de una rama a `main`:

```bash
git switch main
git merge nombre-rama
```

Hay dos casos:

**a) Avance rápido (*fast-forward*).** Si `main` no ha cambiado desde que creaste la rama, Git simplemente "adelanta" `main`. No hay commit de fusión.

```
Antes:    A ── B  (main)
                \
                 C ── D  (mi-rama)

Después:  A ── B ── C ── D  (main y mi-rama)
```

**b) Fusión con commit de fusión.** Si `main` también ha avanzado, Git crea un **commit de fusión** que une las dos historias.

```
          A ── B ── E ──── M  (main)
                \         /
                 C ── D ──   (mi-rama)
```

## 4. Conflictos de fusión

Git sabe combinar solos los cambios si se hacen en **sitios distintos**. Pero si en las dos ramas se cambia **la misma zona de un archivo**, no puede decidir cuál es la buena. Eso es un **conflicto**. No es un error: es Git pidiéndote que decidas tú.

Al fusionar verás algo así:

```
Auto-merging nomina.py
CONFLICT (content): Merge conflict in nomina.py
Automatic merge failed; fix conflicts and then commit the result.
```

Y dentro del archivo, Git marca la zona:

```
def calcular_nomina(horas, tarifa, tiene_hijos):
<<<<<<< HEAD
    # Calcula el sueldo neto de un trabajador
=======
    """Devuelve el sueldo neto mensual."""
>>>>>>> docstring
    if horas <= 160:
```

| Marca | Significado |
|---|---|
| `<<<<<<< HEAD` | Empieza la versión de **tu rama actual** (la que recibe la fusión) |
| `=======` | Separador |
| `>>>>>>> docstring` | Termina la versión de la **rama que traes** |

### Cómo se resuelve, paso a paso

1. `git status` te lista los archivos en conflicto (marcados como `UU` / *both modified*).
2. Abre el archivo. VS Code muestra los botones: **Accept Current Change** (la tuya), **Accept Incoming Change** (la de la otra rama), **Accept Both Changes** (las dos) y **Compare Changes**.
3. Decide qué debe quedar y **borra las marcas** `<<<<<<<`, `=======` y `>>>>>>>`. El archivo debe quedar como código normal.
4. Ejecuta los **tests** para comprobar que todo funciona.
5. `git add archivo` (le dices a Git que ya está resuelto).
6. `git commit -m "Fusiona la rama ..."`.

Si te asustas y quieres volver al estado anterior a la fusión:

```bash
git merge --abort
```

> [!TIP]
> **Para que haya menos conflictos**
>
> - Haz ramas **pequeñas** y de **vida corta**.
> - Trae a menudo los cambios de `main` a tu rama.
> - Comunícate con tu equipo: si dos personas editan lo mismo, habrá conflicto.


## 5. Ramas y remoto

Las ramas se crean **en local**. Para que existan en GitHub hay que subirlas:

```bash
git push -u origin nombre-rama
```

En GitHub, el desplegable de ramas (arriba a la izquierda del listado de archivos) te deja verlas. En tu repositorio local, las ramas del remoto aparecen como `origin/nombre-rama`. Para borrar una rama del remoto: `git push origin --delete nombre-rama`.

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué es una rama y para qué la usarías?
> 2. ¿Qué hace `git switch -c arregla-error`?
> 3. ¿Cuándo se produce un conflicto? ¿Es un error de Git?
> 4. Explica los seis pasos para resolver un conflicto.


---
[← Anterior](../05-github-remoto/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../07-issues-pull-requests/apuntes.md)
