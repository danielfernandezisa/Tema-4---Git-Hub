# Parte 4 · Deshacer cambios y el archivo .gitignore

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Saber deshacer cambios en cada una de las zonas de Git.
> - Corregir el último commit y anular un commit anterior de forma segura.
> - Evitar que archivos innecesarios o peligrosos se suban con `.gitignore`.


## 1. Regla de oro

> Lo que **has guardado en un commit** es muy difícil de perder en Git. Lo que **no has guardado** (cambios sin commit) **sí se puede perder** para siempre.

Por eso conviene hacer commits a menudo. Y por eso hay que tener cuidado con los comandos que descartan cambios.

## 2. ¿Qué quiero deshacer?

| Quiero... | Comando | Seguro |
|---|---|---|
| **Descartar** los cambios de un archivo que aún no he preparado y volver a la última versión guardada | `git restore archivo.py` | ⚠️ **No tiene vuelta atrás** |
| **Sacar un archivo del área de preparación** (deshacer un `git add`) sin perder los cambios | `git restore --staged archivo.py` | ✅ |
| **Corregir el mensaje** (o añadir un archivo olvidado) del **último commit** | `git commit --amend -m "Nuevo mensaje"` | ✅ solo si aún **no has hecho push** |
| **Anular un commit ya hecho** creando otro commit que lo contrarresta | `git revert <hash>` | ✅ también tras hacer push |

### `git restore`: descartar cambios

```bash
git restore nomina.py
```

El archivo vuelve a como estaba en el último commit. **Los cambios que habías hecho se pierden**, no van a ninguna papelera.

### `git restore --staged`: quitar del área de preparación

```bash
git add nomina.py
git restore --staged nomina.py
```

El archivo sigue modificado, pero ya no está preparado para el commit.

### `git commit --amend`: corregir el último commit

Te has equivocado en el mensaje ("Añde notas")... o se te ha olvidado un archivo:

```bash
git commit --amend -m "Añade notas"
```

> [!CAUTION]
> **Nunca uses `--amend` en un commit que ya has subido con push**
>
> `--amend` **reescribe** el commit (le cambia el hash). Si ya lo has subido a GitHub, tu historial y el de GitHub dejarán de coincidir y tendrás problemas.


### `git revert`: anular un commit con seguridad

`revert` **no borra** el commit antiguo: crea un commit **nuevo** que hace lo contrario. El historial queda completo y honesto.

```bash
git log --oneline            # localiza el hash del commit a anular
git revert 2030c80           # (usa el hash de tu commit)
```

```
Antes:     A ── B ── C(commit malo)
Después:   A ── B ── C ── C'(revert: deshace C)
```

Git abrirá el editor para el mensaje; guarda y cierra la pestaña. (Para no abrir editor: `git revert --no-edit <hash>`).

> [!WARNING]
> **Un comando peligroso que existe**
>
> `git reset --hard` borra cambios sin avisar y puede hacer desaparecer commits. **No lo uses** mientras estás aprendiendo, a menos que tu profesor te lo indique.


## 3. El archivo `.gitignore`

Hay archivos que **no deben estar en el repositorio**:

| Qué | Por qué |
|---|---|
| `__pycache__/` y `*.pyc` | Los genera Python automáticamente. Ensucian el historial y cada ordenador genera los suyos |
| `.venv/` (entornos virtuales) | Son enormes y se pueden recrear |
| `.env`, claves, contraseñas, tokens | **Peligrosos**: cualquiera que vea el repositorio los vería |
| Carpetas de tu editor (`.idea/`, `.vscode/` si son personales) | Son preferencias tuyas |

Para decírselo a Git se crea un archivo llamado **`.gitignore`** (con el punto delante) en la carpeta raíz del proyecto:

```
# Python
__pycache__/
*.pyc
.venv/

# Secretos
.env
```

### Cómo se escribe

| Línea | Significado |
|---|---|
| `# texto` | Comentario |
| `*.pyc` | Ignora todos los archivos terminados en `.pyc` |
| `carpeta/` | Ignora esa carpeta entera |
| `.env` | Ignora ese archivo |
| `!importante.txt` | Excepción: este sí se sube |

El propio `.gitignore` **sí** se sube al repositorio, para que todo el equipo use las mismas reglas.

> [!WARNING]
> **`.gitignore` solo afecta a archivos que Git aún no gestiona**
>
> Si ya hiciste commit de un archivo y luego lo añades al `.gitignore`, Git lo seguirá vigilando. Para dejar de seguirlo (sin borrarlo de tu disco):
>
> ```bash
> git rm --cached archivo
> ```


Existen plantillas ya hechas para cada lenguaje. La de Python está en el repositorio [github.com/github/gitignore](https://github.com/github/gitignore) (archivo `Python.gitignore`).

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. Has modificado un archivo y quieres volver a la versión guardada. ¿Qué comando usas y qué riesgo tiene?
> 2. ¿En qué se diferencia `git revert` de borrar el commit?
> 3. ¿Por qué no hay que usar `git commit --amend` después de un `push`?
> 4. ¿Por qué nunca debe subirse un archivo `.env` a un repositorio público?


---
[← Anterior](../03-init-add-commit/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../05-github-remoto/apuntes.md)
