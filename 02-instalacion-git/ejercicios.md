# Parte 2 · Ejercicios

*Tema 4 · Instalación y configuración de Git*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Instalar y configurar Git, y preparar la carpeta donde trabajarás durante todo el tema.


## Ejercicio 2.1 · Instala Git

1. Instala Git siguiendo los apuntes (o comprueba si ya lo tienes).
2. Abre una terminal **nueva** (en VS Code: *Terminal → Nueva terminal*).
3. Ejecuta `git --version`.

## Ejercicio 2.2 · Configura tu identidad

Ejecuta estos comandos con **tus datos**:

```bash
git config --global user.name "Tu Nombre Apellido"
git config --global user.email "tu-correo-de-github@ejemplo.com"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global core.editor "code --wait"
```

Comprueba el resultado con:

```bash
git config --global --list
```

## Ejercicio 2.3 · Crea la carpeta del proyecto

1. En tu ordenador, crea una carpeta llamada **`nomina-git`** (por ejemplo, dentro de *Documentos*). No la pongas dentro de otro repositorio ni en una carpeta sincronizada con OneDrive si puedes evitarlo.
2. Abre esa carpeta en VS Code (*Archivo → Abrir carpeta*).
3. Abre la terminal integrada y ejecuta:

```bash
pwd
ls
```

La ruta de `pwd` debe terminar en `nomina-git`.

## Ejercicio 2.4 · Pregunta

¿Qué diferencia hay entre `git config --global user.name` y `git config user.name`? ¿Cuándo te interesaría usar el segundo?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle**
>
> Un texto (o capturas) con:
> 1. La salida de `git --version`.
> 2. La salida de `git config --global --list`.
> 3. La salida de `pwd` dentro de la carpeta `nomina-git`.
> 4. La respuesta al ejercicio 2.4.
>
> *Antes de enviar, revisa que en la salida de `git config` no aparezca ninguna contraseña ni token (no debería).*


---
[← Anterior](../01-git-y-github/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../03-init-add-commit/ejercicios.md)
