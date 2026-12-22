# Parte 5 · GitHub: el repositorio remoto

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Crear un repositorio en GitHub y conectarlo con tu repositorio local.
> - Subir (`push`) y descargar (`pull`, `clone`) cambios.
> - Escribir un `README.md` con Markdown.


## 1. Repositorio local y repositorio remoto

Hasta ahora tu historial vive **solo en tu ordenador**. Un **repositorio remoto** es una copia del repositorio alojada en otro sitio, normalmente GitHub. Sirve para:

- tener una **copia de seguridad** en la nube,
- **compartir** el proyecto,
- **colaborar** con otras personas,
- trabajar desde varios ordenadores.

Al remoto principal se le llama por convención **`origin`**.

## 2. Crear un repositorio en GitHub

1. En GitHub, pulsa el **+** de arriba a la derecha → **New repository**.
2. Escribe el **nombre** (sin espacios; por ejemplo `nomina-git`).
3. Elige **Public** (cualquiera puede verlo) o **Private** (solo tú y quien invites).
4. **No marques** *Add a README file*, ni *.gitignore*, ni licencia **si ya tienes un repositorio local con commits**. Si lo marcas, GitHub crea un historial distinto y luego no podrás unirlos fácilmente.
5. Pulsa **Create repository**. GitHub te muestra la URL, algo como `https://github.com/tu-usuario/nomina-git.git`.

## 3. Conectar y subir: `remote` y `push`

```bash
git remote add origin https://github.com/tu-usuario/nomina-git.git
git remote -v
git push -u origin main
```

| Comando | Qué hace |
|---|---|
| `git remote add origin URL` | Le dice a Git que existe un remoto llamado `origin` en esa dirección |
| `git remote -v` | Muestra los remotos configurados |
| `git push -u origin main` | Sube la rama `main` a `origin`. La opción `-u` la **vincula** para que la próxima vez baste con `git push` |

La **primera vez**, se abrirá una ventana del navegador para que inicies sesión en GitHub (Git Credential Manager). Autoriza y vuelve a la terminal.

Después, en la web, actualiza la página del repositorio: aparecen tus archivos y la pestaña **Commits** con todo el historial.

## 4. Descargar: `clone`, `pull` y `fetch`

```bash
git clone https://github.com/tu-usuario/nomina-git.git
```

`clone` descarga **una copia completa** (archivos + historial) y deja configurado el remoto `origin`. Crea una carpeta nueva con el nombre del repositorio.

Para traerte los cambios nuevos que haya en GitHub:

```bash
git pull
```

| Comando | Qué hace |
|---|---|
| `git fetch` | **Descarga** los commits nuevos del remoto, pero **no** los mezcla con tu trabajo |
| `git pull` | Hace `fetch` y además **mezcla** los cambios con tu rama actual |

```
                     git push
 Tu repositorio  ────────────────►  GitHub (origin)
    (local)      ◄────────────────
                   git pull / fetch
```

### Cuando `push` te rechaza

Si en GitHub hay commits que tú no tienes (por ejemplo, los hizo un compañero o los hiciste tú desde otro ordenador), `git push` falla:

```
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/...'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally.
```

No es un error grave. Significa: **"primero trae lo que falta"**:

```bash
git pull
git push
```

> [!WARNING]
> **Si al hacer `git pull` se abre un editor**
>
> Git ha mezclado dos historiales distintos y te pide un mensaje para el commit de fusión. Si se abre VS Code, **no cambies nada, guarda y cierra la pestaña** del mensaje. (También puedes evitarlo con `git pull --no-edit`.)


## 5. El README y Markdown

El archivo **`README.md`** es la "portada" de tu repositorio: GitHub lo muestra automáticamente en la página principal. Debe explicar **qué es el proyecto y cómo usarlo**.

Está escrito en **Markdown**, un lenguaje de marcas muy sencillo:

| Si escribes... | Se ve... |
|---|---|
| `# Título` | Título grande (`##` y `###` para subtítulos) |
| `**texto**` | **negrita** |
| `*texto*` | *cursiva* |
| `- elemento` | Lista con viñetas |
| `1. elemento` | Lista numerada |
| `` `código` `` | `código` en línea |
| `[texto](https://url)` | Enlace |
| `![alt](imagen.png)` | Imagen |
| tres comillas invertidas antes y después de varias líneas | Bloque de código |

Las tablas se escriben así:

```
| Entrada | Resultado |
|---|---|
| (100, 10, False) | 900 |
```

Un buen README suele tener: **título**, **descripción**, **cómo se instala/ejecuta**, **ejemplos** y **autor**.

## 6. Público o privado, y licencias

- Un repositorio **público** lo puede ver cualquiera en internet. Es ideal para tu portfolio, pero **no subas nada privado** (contraseñas, datos personales).
- Un repositorio **privado** solo lo ven las personas que invites.
- Una **licencia** (por ejemplo MIT) dice qué pueden hacer otros con tu código. Sin licencia, legalmente nadie puede reutilizarlo.

## 7. Editar desde la web

GitHub permite editar archivos desde el navegador (icono del lápiz) y hacer un commit allí mismo. Eso crea un commit **en el remoto** que tú aún no tienes en local, así que tendrás que hacer `git pull`.

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué hace `git push -u origin main`? ¿Para qué sirve la opción `-u`?
> 2. ¿Qué diferencia hay entre `git fetch` y `git pull`?
> 3. ¿Qué significa el mensaje `rejected ... (fetch first)` y cómo se soluciona?
> 4. ¿Por qué no hay que marcar "Add a README" al crear un repositorio remoto si ya tienes uno local?


---
[← Anterior](../04-deshacer-gitignore/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../06-ramas-conflictos/apuntes.md)
