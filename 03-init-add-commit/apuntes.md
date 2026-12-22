# Parte 3 · Flujo de trabajo local: init, add y commit

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Crear un repositorio y entender las tres zonas de Git.
> - Hacer commits con `git add` y `git commit`.
> - Consultar el historial y los cambios con `git status`, `git log` y `git diff`.
> - Escribir buenos mensajes de commit.


## 1. El repositorio

Un **repositorio** es una carpeta de tu proyecto en la que Git lleva el historial. Para convertir una carpeta normal en repositorio:

```bash
git init
```

Esto crea dentro una carpeta **oculta** llamada `.git`, que es donde Git guarda todo el historial. **No la toques ni la borres**: si la borras, pierdes el historial (los archivos del proyecto no se pierden).

## 2. Las tres zonas de Git

Esta es la idea más importante del tema. Tus archivos pasan por tres zonas:

```
 Directorio de trabajo      Área de preparación        Repositorio
   (working directory)         (staging area)          (historial)
 ┌──────────────────┐  git add  ┌─────────────┐ git commit ┌───────────────┐
 │ Los archivos que │ ────────► │ Lo que vas  │ ─────────► │ Commits       │
 │ editas           │           │ a guardar   │            │ guardados     │
 └──────────────────┘           └─────────────┘            └───────────────┘
```

**Analogía de la maleta:** el directorio de trabajo es tu habitación con todas tus cosas. El área de preparación es la maleta abierta: con `git add` decides qué metes. El commit es cerrar la maleta y ponerle una etiqueta con la fecha y una descripción.

Esto te permite elegir **exactamente qué cambios** van en cada commit.

## 3. Estados de un archivo

| Estado | Significado |
|---|---|
| **Sin seguimiento** (*untracked*) | Git ve el archivo pero todavía no lo gestiona |
| **Modificado** (*modified*) | Estaba guardado en un commit y lo has cambiado |
| **Preparado** (*staged*) | Está en el área de preparación, listo para el próximo commit |
| **Confirmado** (*committed*) | Está guardado en el historial y sin cambios |

## 4. Los comandos básicos

### `git status` — ¿cómo estoy?

Es el comando que **más vas a usar**. Te dice qué archivos están sin seguimiento, modificados o preparados. Ejecútalo siempre que dudes.

```bash
git status
```

Ejemplo de salida cuando tienes un archivo nuevo:

```
On branch main
No commits yet
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        nomina.py
```

### `git add` — preparar cambios

```bash
git add nomina.py        # prepara un archivo concreto
git add .                # prepara todo lo que haya cambiado en la carpeta
```

### `git commit` — guardar una versión

```bash
git commit -m "Añade nomina.py con la función calcular_nomina"
```

La opción `-m` es el **mensaje** del commit. Si no la pones, Git abre un editor para que lo escribas.

Atajo: `git commit -am "mensaje"` prepara y guarda **los archivos que ya estaban en el historial** (no incluye archivos nuevos).

### `git log` — ver el historial

```bash
git log               # versión completa: autor, fecha, mensaje, hash
git log --oneline     # una línea por commit (la más cómoda)
```

Ejemplo:

```
e2702c8 Corrige la ayuda familiar (50 euros)
f969829 Corrige el límite de la retención del 20 %
dc29136 Corrige las horas extra (160 en vez de 161)
8cf17b8 Añade test_nomina.py
c4c4e2d Añade nomina.py con la función calcular_nomina
```

Cada commit tiene un **identificador (hash)**, que son esas letras y números (`e2702c8`). Es único y sirve para referirte a ese commit. Si el historial es largo y se queda "pegado" en pantalla, sal con la tecla `q`.

### `git diff` — ver qué ha cambiado

```bash
git diff              # cambios que aún NO has preparado
git diff --staged     # cambios que ya has preparado con git add
git show              # el último commit y lo que cambió
```

En la salida, las líneas con `-` (rojo) son las que se quitan y las líneas con `+` (verde) son las que se añaden:

```
-        extra = horas - 161
+        extra = horas - 160
```

## 5. Un buen mensaje de commit

El mensaje es lo que te permitirá entender el historial dentro de tres meses. Reglas:

- Escríbelo en **imperativo**, como una orden: "Añade", "Corrige", "Elimina", "Cambia".
- Que describa **qué hace el commit**, de forma corta (una línea).
- **Un commit = un propósito.** No mezcles tres cosas distintas en uno.

| ❌ Mal | ✅ Bien |
|---|---|
| `cambios` | `Corrige las horas extra (160 en vez de 161)` |
| `arreglado` | `Corrige el límite de la retención del 20 %` |
| `asdf` | `Añade test_nomina.py` |
| `he hecho muchas cosas` | `Añade README con instrucciones` |

> [!TIP]
> **Commits pequeños y frecuentes**
>
> Es mejor hacer muchos commits pequeños que uno gigante al final. Si algo falla, sabrás exactamente qué commit lo causó, y será fácil deshacerlo.


> [!WARNING]
> **Si ves caracteres raros en las tildes**
>
> En algunas terminales de Windows, las tildes y la ñ de los mensajes pueden verse mal. No es grave. Si te pasa, puedes escribir los mensajes **sin tildes** (por ejemplo "Anade") o usar el panel de Git de VS Code, que no tiene este problema.


## 6. La rama principal: `main`

Cuando haces tu primer commit estás en la rama principal. Hoy se llama **`main`** (en tutoriales antiguos verás `master`, es lo mismo). Si tu repositorio se creó con `master`, lo renombras así:

```bash
git branch -M main
```

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Cuáles son las tres zonas de Git y qué comando mueve un cambio de una a la siguiente?
> 2. ¿Qué diferencia hay entre `git add` y `git commit`?
> 3. ¿Para qué sirve `git status`?
> 4. Escribe dos mensajes de commit buenos y dos malos para un cambio que corrige un error en una función.


---
[← Anterior](../02-instalacion-git/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../04-deshacer-gitignore/apuntes.md)
