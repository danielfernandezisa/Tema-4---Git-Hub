# Parte 7 · Colaboración: Issues y Pull Requests

*Tema 4 · Apuntes*

> [!NOTE]
> **🎯 Objetivos de esta parte**
>
> - Entender cómo se colabora en un proyecto con GitHub.
> - Abrir y gestionar *issues*.
> - Hacer un *fork* y proponer cambios con un *Pull Request*.
> - Revisar el código de otra persona.


## 1. Dos formas de colaborar

| Forma | Cuándo se usa |
|---|---|
| **Colaborador directo** | Eres del equipo: el dueño te da permiso de escritura y subes tus ramas al mismo repositorio |
| **Fork + Pull Request** | No tienes permiso (por ejemplo, un proyecto open source): haces **tu copia** y **propones** tus cambios para que el dueño decida |

En esta parte practicamos la segunda, que es la que se usa en el software libre y vale para cualquier caso.

## 2. Issues

Un **issue** es una nota dentro del repositorio: un **error** que has encontrado, una **mejora** que propones o una **tarea** pendiente. Es la lista de trabajo del proyecto.

Un buen issue tiene:

- **Título claro**: "Falta la sección de requisitos en el README", no "Problema".
- **Descripción**: qué pasa, cómo reproducirlo (si es un error), qué esperabas y qué ha pasado.
- **Etiquetas** (*labels*): `bug`, `enhancement`, `documentation`... las pone quien administra el repositorio.
- **Asignado** (*assignee*): quién se encarga.

Cada issue tiene un **número** (`#1`, `#2`...). Con ese número puedes referirte a él desde cualquier commit o PR: `#1`.

## 3. Fork

Un **fork** es una **copia de un repositorio ajeno en tu cuenta**. Es tuya: puedes subir ramas y cambiar lo que quieras sin afectar al original.

```
 Repo original (de Ana)  ◄────── Pull Request ───────  Fork (de Luis)
   github.com/ana/nomina-git                         github.com/luis/nomina-git
                                                              │
                                                       clone / push
                                                              ▼
                                                    Ordenador de Luis
```

Para hacerlo: en la página del repositorio, botón **Fork** (arriba a la derecha) → **Create fork**. Después **clonas tu fork** (no el original) y trabajas con normalidad.

## 4. Pull Request (PR)

Un **Pull Request** es una **petición** que dice: *"He hecho estos cambios en mi rama. ¿Quieres incorporarlos?"*. Permite al dueño **revisarlos y discutirlos** antes de fusionarlos.

### El flujo completo

1. (Opcional) Alguien abre un **issue**: `#1`.
2. Haces **fork** y **clonas** tu fork.
3. Creas una **rama** para el cambio: `git switch -c arregla-readme`.
4. Haces **commits**.
5. Subes la rama a tu fork: `git push -u origin arregla-readme`.
6. En GitHub aparece un aviso amarillo **Compare & pull request**. Lo pulsas, escribes el **título** y la **descripción** y creas el PR.
7. El dueño **revisa**: comenta, pide cambios o aprueba.
8. Si hace falta, haces más commits **en la misma rama** y los subes: el PR se actualiza solo.
9. El dueño pulsa **Merge pull request**.
10. Se cierra el PR y, si lo indicaste, también el issue.

### Cerrar issues automáticamente

Si en la descripción del PR escribes **`Closes #1`** (o `Fixes #1`, `Resolves #1`), cuando se fusione el PR GitHub **cierra solo** el issue número 1.

### Formas de fusionar en GitHub

Al pulsar el botón verde hay tres opciones: **Merge commit** (conserva todos los commits y añade uno de fusión), **Squash and merge** (junta todos los commits del PR en uno) y **Rebase and merge** (los reaplica en línea recta). Para empezar, usa **Merge commit**.

## 5. Revisión de código (*code review*)

Revisar el código de otros es una de las tareas habituales de un desarrollador. En la pestaña **Files changed** del PR puedes:

- **Comentar una línea concreta** (pasa el ratón sobre la línea y pulsa **+**).
- Terminar la revisión con **Comment**, **Approve** (aprobar) o **Request changes** (pedir cambios).

Cómo dar feedback:

- Sé **concreto**: "Aquí falta un espacio" mejor que "esto está mal".
- Habla del **código**, no de la persona.
- **Pregunta** si algo no lo entiendes: "¿Por qué has elegido 160 aquí?".
- Reconoce también lo que está **bien hecho**.

Cómo recibirlo: no te lo tomes a mal. La revisión mejora el código y es una de las mejores formas de aprender.

## 6. Otros conceptos útiles

- **Proteger `main`:** en proyectos serios se configura para que nadie pueda subir directamente a `main`: todo cambio debe pasar por un PR aprobado.
- **Sincronizar tu fork:** si el repositorio original avanza, tu fork se queda atrás. En GitHub hay un botón **Sync fork** para ponerlo al día.
- **PR con conflicto:** si `main` ha cambiado y tu PR choca, GitHub avisa de que hay conflictos y hay que resolverlos (como en la parte 6) antes de fusionar.

> [!TIP]
> **Comprueba lo que has aprendido**
>
> 1. ¿Qué es un fork y en qué se diferencia de un clon?
> 2. Describe en pasos el camino desde "veo un error" hasta "mi arreglo está en el proyecto".
> 3. ¿Qué pasa si escribes `Closes #3` en la descripción de un PR?
> 4. Escribe un comentario de revisión **constructivo** para una línea que tiene un nombre de variable poco claro.


---
[← Anterior](../06-ramas-conflictos/apuntes.md) · [Índice](../README.md) · [Ejercicios de esta parte](ejercicios.md) · [Siguiente →](../08-github-actions/apuntes.md)
