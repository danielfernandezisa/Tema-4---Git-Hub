# Parte 7 · Ejercicios

*Tema 4 · Colaboración: Issues y Pull Requests*

> [!NOTE]
> **🎯 Qué vas a hacer**
>
> Colaborar con un compañero: cada uno propone una mejora en el repositorio del otro mediante un issue y un Pull Request, y la revisa.


Trabajáis **por parejas**: una persona es **A** y otra **B**. Después **cambiáis los roles** y repetís. Vuestros repositorios `nomina-git` deben ser **públicos**.

> [!NOTE]
> **Si no tienes pareja**
>
> Haz el ejercicio **tú solo en tu repositorio**: abre un issue en tu repo, crea la rama, abre el PR hacia tu propio `main` y fusiónalo tú. Salta el paso del fork.


## Ejercicio 7.1 · B abre un issue en el repositorio de A

1. B entra en el repositorio `nomina-git` de A (intercambiad las URL) y abre la pestaña **Issues → New issue**.
2. Título: `Falta la sección de requisitos en el README`.
3. Descripción: explica qué falta y qué esperarías ver (versión de Python, cómo ejecutar los tests).
4. Pulsa **Submit new issue**. Apunta su número (probablemente `#1`).
5. A (dueño) añade la etiqueta **documentation** al issue.

## Ejercicio 7.2 · B hace el fork y propone el cambio

1. B pulsa **Fork** en el repositorio de A y crea el fork.
2. B **clona su fork** (la URL tiene el usuario de B):

```bash
git clone https://github.com/USUARIO-DE-B/nomina-git.git nomina-de-a
cd nomina-de-a
```

3. Crea una rama y haz el cambio:

```bash
git switch -c readme-requisitos
```

   Añade al `README.md` una sección `## Requisitos` (versión de Python, cómo ejecutar los tests).

4. Commit y subida:

```bash
git add README.md
git commit -m "Añade sección Requisitos al README (#1)"
git push -u origin readme-requisitos
```

5. En GitHub, pulsa **Compare & pull request**. Comprueba que el PR va **hacia el repositorio de A** (rama `main`).
6. Título: `Añade sección Requisitos al README`. En la descripción explica qué has hecho y escribe **`Closes #1`** (usa el número real del issue).
7. Pulsa **Create pull request**.

## Ejercicio 7.3 · A revisa el PR

1. A abre la pestaña **Pull requests** y entra en el PR de B.
2. En **Files changed**, comenta **una línea** concreta con una sugerencia o una pregunta. Termina la revisión con **Request changes** (o **Comment**).
3. B responde haciendo **otro commit en la misma rama** y subiéndolo (`git push`). El PR se actualiza solo.
4. A vuelve a revisar y pulsa **Approve**.
5. A pulsa **Merge pull request → Confirm merge**.
6. Comprueba que el **issue #1 se ha cerrado** solo.

## Ejercicio 7.4 · A trae los cambios

En su carpeta `nomina-git` local:

```bash
git switch main
git pull
git log --oneline --graph
```

Debe aparecer el commit de B y el commit de fusión del PR.

## Ejercicio 7.5 · Cambio de roles

Repetid los ejercicios 7.1 a 7.4 intercambiando los papeles. El contenido del cambio puede ser otro (por ejemplo, un ejemplo nuevo en la tabla del README o una sección "Autor").

## Ejercicio 7.6 · Reflexión

En 4-5 líneas: ¿qué comentario de revisión recibiste, qué cambiaste a raíz de él y qué te ha parecido este flujo comparado con editar el archivo directamente?

> [!IMPORTANT]
> **📤 Qué entregar en Moodle (cada alumno)**
>
> 1. La **URL del issue** que abriste (cerrado).
> 2. La **URL del Pull Request** que enviaste (fusionado).
> 3. La **URL del Pull Request** que revisaste.
> 4. La reflexión del ejercicio 7.6.


---
[← Anterior](../06-ramas-conflictos/ejercicios.md) · [Índice](../README.md) · [Apuntes de esta parte](apuntes.md) · [Siguiente →](../08-github-actions/ejercicios.md)
