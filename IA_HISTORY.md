# IA_HISTORY.md — Registro de Uso de IA

**Alumno/a:** <!-- Tu nombre completo -->
**Fecha:** <!-- Fecha del examen, ej: 21/04/2026 -->

---

> **Instrucciones:** Documentar los 2 prompts más importantes que usaste durante el examen.
> Completar **todas** las secciones con criterio propio. No se trata de copiar lo que generó la IA — se evalúa tu capacidad de analizar, detectar errores y tomar decisiones técnicas fundamentadas.
>
> **Mínimo por sección de análisis: 3 oraciones.** Respuestas de una línea no se consideran válidas.

---

> **Ejemplo de análisis insuficiente** ❌
> _"La IA generó el código y funcionó bien."_
>
> **Ejemplo de análisis aceptable** ✅
> _"La IA reemplazó los `<div>` por etiquetas semánticas, pero usó `<section>` para la navegación en lugar de `<nav>`. Lo detecté al revisar la estructura en DevTools. Técnicamente es incorrecto porque `<nav>` tiene un rol ARIA implícito que `<section>` no tiene, así que lo corregí manualmente."_

---

## Prompt 1

### Momento del proceso

```
<!--
  Indicá en qué punto del examen usaste este prompt.
  No es sobre la hora exacta — es sobre el contexto: ¿qué estabas intentando resolver cuando recurriste a la IA?
  : "queria acortar el tiempo de corregir cada etiqueta a mano, aun que tive varios errores que luego tuve que corregir me tomo algo de tiempo pero pude solucionarlo."
  
  : " algo con lo que me tope fue que si no era muy espefico con el prompt no me daba el resultado que queria aun que era algo que sabia supongo que por los nervios intente hacerlo lo mas rapido que pude"
  : " tambien intente resolver los errores del la etiqueta que estaba en html que actuaba como css"
-->
```

### Lo que le pedí a la IA

```
<!-- Reemplazar todos los <div> y <span> estructurales por etiquetas semánticas: <header>, <nav>, <main>, <section>, <article>, <footer>, etc.
Agregar alt descriptivo a todas las imágenes.
Asociar cada campo del formulario con su <label> correspondiente (usando for e id).
Reemplazar los falsos botones (<div class="btn">) por elementos <button>.
Corregir la paleta de colores para cumplir WCAG AA (contraste mínimo 4.5:1 para texto normal).
Agregar lang="es" al <html> y <meta name="viewport"> en el <head>. 

------------

vuelve este HTML  a un HTML semantico que cumpla todas las gerrarquias, aparte de las etiquetas no cambies nada mas modifica todo dentro de este archivo no crees otro, solo utiliza HTML semantico Agregar alt descriptivo a todas las imágenes, Asociar cada campo del formulario con su <label> correspondiente (usando for e id, Reemplazar los falsos botones (<div class="btn">) por elementos <button>, Corregir la paleta de colores para cumplir WCAG AA (contraste mínimo 4.5:1 para texto normal), Agregar lang="es" al <html> y <meta name="viewport"> en el <head>

--------------
veo que dan algunos divs si hay una etiqueta HTML que cumpla la misma funcion cambialo 


-->
```

### Análisis del resultado obtenido

```
<!--
  Describí con tus propias palabras qué generó la IA. No copies el código ni la respuesta — analizála.
  Mínimo 3 oraciones. Respondé:
  - ¿Qué enfoque tomó la IA para resolver el problema?
  primero por lo que vi intento agregar un archivo python para madofocar todo no entendi porque lo hizo pero luego le pedi que no lo haga y que solo modifique HTML de forma semantica repestando las etiquetas.
  - ¿El resultado era lo que esperabas? ¿Por qué sí o por qué no?
  querias que lo resuelva todo rapido pero  no pensaba mucho como decircelo me dio tantos errres que tuve que eliminar todo y volver a clonar el repositorio, aparte tenia otro archivos html y css, la IA menclo ambos... bueno al final pude resolverlo pero tuve que ser muy especifico con lo que queria.
  - ¿Qué parte te resultó útil como punto de partida?
  diria que las espeficaiones y las peticiones claras a que modificar, incluyo bastate en como resolver este examen. 
-->
```

### Qué debí corregir manualmente y por qué

```
<!--
  Esta sección es la más importante. Sé específico/a. Mínimo 3 oraciones.
  Respondé:
  - ¿Qué error concreto tenía el resultado? (semántico, de accesibilidad, lógico, de estilo, etc.)
  no corrigi nada manualmente, hice que la IA lo haga porque es el segundo dia que uso google antigravity y no entendi, me faltarons errores donde tenias que ser muy especifico para que los arreglara.
  - ¿Cómo lo detectaste? (al probarlo en el browser, al leer el código, al ver la consola...)
  en la consola me salto error varias veces y no se modificaba nada del CSS, se llego a aliminar todo porque confundio otro archivo CSS y mando todo el codigo ahi. 
  - ¿Por qué estaba técnicamente incorrecto o insuficiente?
  porque el codigo lo maando a otro archivo css de otra carpeta.
  - ¿Qué cambiaste exactamente para que funcionara bien?
  elimine todo y volvi a clonar el repositorio. para avanzar desde cero y sin problemas, tuve que eliminar la otra carpeta con el html y css que tenia.
  Si no corregiste nada, explicá por qué el resultado era correcto tal como estaba.
-->
```

---

## Prompt 2

### Momento del proceso

```
<!--
  Indicá en qué punto del examen usaste este prompt.
  No es sobre la hora exacta — es sobre el contexto: ¿qué estabas intentando resolver cuando recurriste a la IA?
  necesitaba que arregle los errores del codigo CSS
-->
```

### Lo que le pedí a la IA

```
<!-- necesito que en este archivo style.css tengas las siguientes reglas, Definir layout macro con grid-template-areas para header, main y footer, Usar display: flex para la barra de navegación y las etiquetas de habilidades (.tags) -->
```

### Análisis del resultado obtenido

```
<!--
  Describí con tus propias palabras qué generó la IA. No copies el código ni la respuesta — analizála.
  Mínimo 3 oraciones. Respondé:
  - ¿Qué enfoque tomó la IA para resolver el problema?
  modifico y elimino etiquetas que estaban demas. 
  - ¿El resultado era lo que esperabas? ¿Por qué sí o por qué no?
  sinceramente si era lo que espera no me armo tanto complicaciones. 
  - ¿Qué parte te resultó útil como punto de partida?
  ser especifico en esta peticion.
-->
```

### Qué debí corregir manualmente y por qué

```
<!--
  Esta sección es la más importante. Sé específico/a. Mínimo 3 oraciones.
  Respondé:
  - ¿Qué error concreto tenía el resultado? (semántico, de accesibilidad, lógico, de estilo, etc.)
  tuve algunos problemas con el HTML semantico.
  - ¿Cómo lo detectaste? (al probarlo en el browser, al leer el código, al ver la consola...)
  estaba revisando las etiqueta y si que avias todabia varios DIVs le dije a la IA que si exite una etiqueta HTML que cumpla la misma funcion que el div lo cambie.

  - ¿Por qué estaba técnicamente incorrecto o insuficiente?
  porque usaba las etiquetas semanticas que deberia usar para posicionarse mas alto en las busquedas. 
  - ¿Qué cambiaste exactamente para que funcionara bien?
  pedi que modifique los DIVs que no cumplian ninguna funcion por otras etiquetas mas adecuadas.
  Si no corregiste nada, explicá por qué el resultado era correcto tal como estaba.
-->
```

---

## Reflexión final

```
<!--
  Mínimo 3 oraciones. Respondé:
  - ¿Qué tipo de errores repitió la IA que tuviste que corregir?
  vi que varias veces me creaba archivos en Python, le pedi que no lo haga y que solo modifique HTML.
  - ¿Hubo algo que la IA resolvió bien a la primera sin que necesitaras tocarlo?
  si, todo el codigo de javascript no encontre ningun problema, probe si funcionaron y funcionaron bien. utilice lo siguiente, queria ser los mas especifico posible:

crea una función que cumpla con lo siguiente 
funcion:
tipo: 
Que debe hacer: 


  - ¿Cambiarías la forma en que le pedís cosas a la IA la próxima vez? ¿Por qué?
  cambiaria vastate, siento que si divido mejor los procesos y ser mas estricto con las reglas que deberia cumplir de esta manera el resultado seria mas profecional. 
-->
```
