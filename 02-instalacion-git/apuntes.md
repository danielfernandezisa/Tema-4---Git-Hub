# Parte 2 · Instalación y configuración de Git

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Instalar Git y comprobar que funciona.
> - Manejar lo básico de la terminal.
> - Configurar tu identidad en Git y entender cómo te identificas ante GitHub.


## 1. Instalar Git

| Sistema | Cómo se instala |
|---|---|
| **Windows** | Descarga el instalador desde [git-scm.com/downloads](https://git-scm.com/downloads) y ejecútalo. Puedes dejar **casi todas las opciones por defecto**. Si te pregunta por el editor, elige **Visual Studio Code**. |
| **Linux (Ubuntu/Debian)** | `sudo apt install git` |
| **macOS** | `xcode-select --install` (o `brew install git` si usas Homebrew) |

Para comprobar que está instalado, abre una **terminal** y escribe:

```bash
git --version
```

Debe salir algo como `git version 2.43.0` (el número puede ser distinto).

> [!WARNING]
> **Si ya tenías la terminal abierta**
>
> Después de instalar Git, **cierra y vuelve a abrir** VS Code o la terminal. Si no, no reconocerá el comando `git`.


## 2. Un poco de terminal

Git se usa sobre todo desde la **terminal** (también llamada consola o línea de comandos). En VS Code la tienes integrada: menú **Terminal → Nueva terminal** (atajo `Ctrl + ñ` o ``Ctrl + ` ``).

Cuatro comandos que necesitas:

| Comando | Qué hace |
|---|---|
| `pwd` | Muestra en qué carpeta estás |
| `ls` | Lista los archivos de la carpeta (en Windows también vale `dir`) |
| `cd carpeta` | Entra en una carpeta. `cd ..` sube un nivel |
| `mkdir nombre` | Crea una carpeta nueva |

La terminal **siempre trabaja sobre una carpeta**: antes de usar Git, comprueba con `pwd` que estás en la carpeta de tu proyecto.

## 3. Presentarte a Git (se hace una sola vez)

Cada commit lleva el **nombre y el correo** de quien lo hizo, así que Git necesita saber quién eres:

```bash
git config --global user.name "Nombre Apellido"
git config --global user.email "tucorreo@ejemplo.com"
```

- Usa el **mismo correo que tu cuenta de GitHub** para que tus commits aparezcan asociados a tu perfil. (GitHub también ofrece un correo privado "noreply" en *Settings → Emails* si no quieres mostrar el tuyo.)

Tres ajustes más que nos ahorrarán problemas durante el tema:

```bash
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global core.editor "code --wait"
```

| Ajuste | Para qué sirve |
|---|---|
| `init.defaultBranch main` | Los repositorios nuevos empiezan con la rama `main` (el nombre actual en GitHub; antes era `master`) |
| `pull.rebase false` | Hace que `git pull` combine los cambios con el método estándar (*merge*) y evita un error al sincronizar |
| `core.editor "code --wait"` | Cuando Git necesite que escribas un mensaje, usará VS Code en lugar de Vim |

Para ver tu configuración:

```bash
git config --global --list
git config user.name
```

> [!NOTE]
> **¿Qué significa `--global`?**
>
> Con `--global` el ajuste vale para **todos** tus repositorios (se guarda en tu usuario). Sin `--global`, el ajuste vale solo para el repositorio donde estás.


## 4. Cómo te identificas ante GitHub

Cuando subas código a GitHub (`git push`), GitHub tiene que saber que eres tú. **Desde 2021 ya no se puede usar la contraseña** de tu cuenta desde Git. Hay tres formas:

| Método | Descripción |
|---|---|
| **Git Credential Manager** (HTTPS) | Viene con Git para Windows y macOS. La **primera vez** que hagas `push` se abre el navegador, inicias sesión en GitHub y queda guardado. **Es el que usaremos.** |
| **Token personal** (PAT) | Una "contraseña" larga generada desde GitHub que pegas en lugar de tu contraseña |
| **Clave SSH** | Un par de claves que generas; más cómodo a largo plazo, pero más pasos |

> [!CAUTION]
> **Nunca compartas ni subas credenciales**
>
> Un token, una contraseña o una clave **nunca** se pegan en el código, ni en un chat, ni se suben a un repositorio. Si crees que se ha filtrado uno, bórralo desde GitHub (*Settings → Developer settings*) y crea otro.


## 5. Git dentro de VS Code

VS Code incluye un panel de Git (icono de ramas en la barra izquierda, atajo `Ctrl + Mayús + G`) con el que puedes preparar archivos, hacer commits y ver diferencias con el ratón.

Durante este tema vamos a usar **la terminal**, porque así entiendes lo que está pasando de verdad. Cuando lo domines, el panel te dará comodidad.

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué comando te dice qué versión de Git tienes instalada?
> 2. ¿Para qué sirve `git config --global user.name`?
> 3. ¿Qué diferencia hay entre ejecutar `git config` con `--global` y sin él?
> 4. ¿Por qué no puedes usar la contraseña de GitHub para hacer `push`? ¿Qué método usaremos?


---
[← Anterior](../01-git-y-github/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../03-init-add-commit/apuntes.md)
