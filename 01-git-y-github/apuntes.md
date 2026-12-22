# Parte 1 · ¿Qué es el control de versiones? Git y GitHub

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Entender para qué sirve un sistema de control de versiones.
> - Distinguir **Git** de **GitHub** (no son lo mismo).
> - Conocer el vocabulario básico que usaremos en todo el tema.


## 1. El problema

Seguro que alguna vez has tenido una carpeta así:

```
practica_final.py
practica_final_v2.py
practica_final_v2_BUENA.py
practica_final_v2_BUENA_DEFINITIVO.py
practica_final_v2_BUENA_DEFINITIVO_de_verdad.py
```

Y seguro que también te ha pasado alguna de estas:

- "Funcionaba ayer y hoy no, y **no sé qué he tocado**."
- "He borrado una función y ahora la necesito."
- "Mi compañero y yo hemos editado el mismo archivo y uno ha **pisado** el trabajo del otro."
- "Se me ha roto el ordenador y **he perdido el proyecto**."

Todo esto se resuelve con un **sistema de control de versiones** (en inglés, *VCS: Version Control System*).

## 2. ¿Qué es un sistema de control de versiones?

Es una herramienta que **guarda el historial de cambios** de un proyecto. Para cada cambio recuerda:

| Qué guarda | Ejemplo |
|---|---|
| **Qué** cambió | Se ha modificado la línea 5 de `nomina.py` |
| **Quién** lo hizo | Ana Pérez |
| **Cuándo** | 22 de diciembre, 10:41 |
| **Por qué** | "Corrige las horas extra" (el mensaje que escribe la persona) |

Con esto se consigue:

- **Volver atrás**: puedes recuperar cualquier versión anterior.
- **Probar sin miedo**: si el experimento sale mal, lo descartas.
- **Trabajar en equipo**: varias personas editan el mismo proyecto sin pisarse.
- **Copia de seguridad**: si el historial está también en la nube, no pierdes nada.

## 3. Tipos de sistemas de control de versiones

| Tipo | Cómo funciona | Ejemplos |
|---|---|---|
| **Local** | El historial está solo en tu ordenador | Copias de carpetas, RCS |
| **Centralizado** | Hay **un servidor** con el historial. Sin conexión no puedes trabajar con él | Subversion (SVN) |
| **Distribuido** | **Cada persona** tiene una copia completa del historial. Se puede trabajar sin internet y sincronizar después | **Git**, Mercurial |

Git es hoy el estándar de la industria: lo vas a encontrar en prácticamente cualquier empresa de desarrollo.

## 4. Git y GitHub: no son lo mismo

| | **Git** | **GitHub** |
|---|---|---|
| **Qué es** | Un **programa** que instalas en tu ordenador | Una **página web / servicio** en internet |
| **Para qué** | Llevar el historial de tu proyecto | Guardar repositorios Git en la nube y **colaborar** |
| **Funciona sin internet** | Sí | No |
| **Quién lo creó** | Linus Torvalds, en 2005, para el kernel de Linux | Empresa fundada en 2008; hoy pertenece a Microsoft |

**Analogía:** Git es como el "historial de versiones" de un documento, pero en tu ordenador. GitHub es como una carpeta compartida en la nube donde subes ese documento con todo su historial para que otras personas puedan verlo y trabajar en él.

Existen alternativas a GitHub que funcionan igual porque usan Git por debajo: **GitLab** y **Bitbucket**. Lo que aprendas aquí te sirve para todas.

## 5. Vocabulario básico

| Término | Significado |
|---|---|
| **Repositorio** (*repo*) | Un proyecto con todo su historial de cambios |
| **Commit** | Una "foto" del proyecto en un momento dado, con un mensaje que explica qué se ha hecho |
| **Rama** (*branch*) | Una línea de trabajo independiente dentro del repositorio |
| **Remoto** (*remote*) | Una copia del repositorio que está en otro sitio (por ejemplo, en GitHub) |
| **Clone** | Descargar una copia completa de un repositorio remoto |
| **Push** | Subir tus commits al remoto |
| **Pull** | Traer los commits nuevos del remoto a tu ordenador |
| **Fork** | Copia de un repositorio ajeno en tu propia cuenta |
| **Pull Request (PR)** | Petición para que tus cambios se incorporen a un repositorio |
| **Issue** | Una tarea, error o idea anotada en el repositorio |

## 6. Cómo encaja todo

```
   TU ORDENADOR (Git)                          INTERNET (GitHub)
 ┌───────────────────────┐   git push  ───►  ┌─────────────────────┐
 │  Repositorio local    │                   │  Repositorio remoto │
 │  (todo el historial)  │   ◄───  git pull  │  (copia en la nube) │
 └───────────────────────┘                   └─────────────────────┘
```

Trabajas en tu ordenador con Git, y cuando quieres compartir o guardar en la nube sincronizas con GitHub.

## 7. ¿Por qué esto importa en DAM?

- En las **empresas** (incluida tu formación en empresa), todo el código se gestiona con Git. Es una de las cosas que más se pregunta en las entrevistas.
- Tu cuenta de GitHub es tu **portfolio**: los empleadores miran tus repositorios.
- Lo usarás en el resto del ciclo: Programación, Acceso a Datos, proyecto final...
- Permite **automatizar las pruebas** que has aprendido en el Tema 3 (lo veremos en la última parte).

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué cuatro cosas recuerda un sistema de control de versiones de cada cambio?
> 2. ¿Cuál es la diferencia entre Git y GitHub? Explícala con tus palabras.
> 3. ¿Qué ventaja tiene un sistema **distribuido** frente a uno **centralizado**?
> 4. ¿Qué es un commit?


---
[← Índice](../README.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../02-instalacion-git/apuntes.md)
