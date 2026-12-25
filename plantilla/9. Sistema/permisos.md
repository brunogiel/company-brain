# permisos.md · quién ve y quién cambia qué

> Opcional. Al instalar, lo normal es que todos tengan edición en toda la base. El coach dice:
> «Por ahora tenés acceso de escritura en toda la base». Cuando la organización quiere ordenar los
> permisos, el coach propone este diseño y ayuda a aplicarlo en el Drive, de a un paso.

La base no inventa permisos: usa los de Google Drive. Una regla escrita se puede ignorar; un permiso del
Drive decide qué ve cada persona y qué se sincroniza.

## Qué ofrece el Drive según el plan

| | Cuentas de Gmail (Drive personal) | Google Workspace (unidad compartida) |
|---|---|---|
| Roles | Lector, Comentador, Editor | Lector, Comentador, Colaborador, Administrador de contenido, Administrador |
| ¿Editar sin poder borrar ni mover? | No: un Editor puede borrar o sacar archivos de la carpeta | Sí: el Colaborador edita y sube, pero no borra ni mueve |
| ¿Una subcarpeta con menos acceso que la de arriba? | Sí: «acceso limitado» | Sí: lo configura el Administrador |
| Historial de versiones | Sí, por archivo | Sí, por archivo |

## Cuatro tipos de usuario

| Tipo | Con Gmail | Con Workspace | Qué le puede pedir a Claude |
|---|---|---|---|
| Dueño de la base | Dueño de la carpeta | Administrador | Todo, incluido `9. Sistema` |
| Responsable de un área | Editor en su área, Lector en el resto | Administrador de contenido en su área | Cambios en su área |
| Integrante | Editor en su área, Lector en el resto | Colaborador en su área | Pedir y proponer |
| Solo consulta | Lector (Editor solo en `0. Inbox/`) | Lector (Colaborador solo en `0. Inbox/`) | Preguntar y dejar propuestas en el Inbox |

Un área con información delicada (sueldos, datos de clientes) puede no compartirse con quienes no la
trabajan: en ese caso no la ven, ni la leen.

## Cómo se arma en el Drive

1. `9. Sistema/` con acceso limitado: la edita solo el dueño y el resto la lee.
2. Dentro de `9. Sistema/`, `corridas/` y `correcciones/` se comparten con **edición para todo el equipo**:
   cada persona anota ahí sus corridas. El Drive permite dar más acceso a una subcarpeta que a la de arriba.
3. `0. Inbox/` también se comparte con **edición para todo el equipo**, incluso para quien en el resto solo lee.
   Sin eso, la propuesta de un Lector queda en su compu y no le llega a nadie. Con cuentas de Gmail, quien edita
   también puede borrar ahí: lo cubre el historial de versiones.
4. `9. Sistema/solo-dueño/` con acceso limitado: solo el dueño la abre.
5. Cada carpeta de `1. Áreas/` se comparte según su tabla «Quién tiene acceso».
6. `2. Recursos/` y el `CLAUDE.md` raíz: los edita el dueño.
7. Si la base vive en una unidad compartida, cada persona marca la carpeta como «disponible sin conexión» en
   Drive para escritorio. Así Claude la lee siempre.

Después de cambiar permisos, se corre `mapa --personas` para actualizar la vista del dueño.

## Lo que el Drive no frena

- **La copia local.** Claude Code trabaja sobre la copia de la carpeta que está en la compu. Si alguien con
  permiso de Lector le pide a Claude que cambie un archivo, la copia local cambia, pero el Drive no sincroniza
  ese cambio. Por eso la regla escrita también vale: Claude no edita lo que el permiso no deja editar, y avisa.
- **Un Editor con Gmail puede borrar.** Lo cubren el historial de versiones del Drive y la copia mensual
  (ver `9. Sistema/LEEME.md`).
- **Quién pide.** Claude no verifica identidades: trabaja con la cuenta de quien abrió la conversación.

Antes de confiar en el diseño, conviene probarlo con una cuenta de Lector: abrir la base, pedirle a Claude un
cambio y ver qué pasa en el Drive.

## Cuando alguien se va

Lo guía el coach (modo «Cuando alguien se va»):
1. Se le quita el acceso a la carpeta en el Drive y su asiento de Claude.
2. Sus rutinas pasan al suplente, que las vuelve a programar desde su cuenta.
3. Se revisan las conexiones que autorizó con su cuenta (`2. Recursos/conexiones.md`).
4. Se lo saca de la tabla de personas y de las tablas «Quién tiene acceso».
5. Se pide que desmarque la carpeta «disponible sin conexión» en su compu.
