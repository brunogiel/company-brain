# conexiones.md · con qué se conecta Claude y con qué permiso

> Una fila por conexión. La aprueba el dueño. **Las claves y contraseñas nunca se escriben acá ni en
> ningún archivo de la base**: viven en el conector o en el gestor de contraseñas de la organización.

| Conexión | Para qué | Quién la autorizó | Con qué cuenta | Alcance | Solo lectura | Si escribe: cómo se deshace |
|---|---|---|---|---|---|---|
| *(ejemplo)* Mail de administración | leer facturas y armar borradores | `<dueño>` | `<casilla>` | esa casilla | lee y arma borradores, no manda | se borra el borrador |
| *(ejemplo)* Planillas | leer y escribir las de `enlaces.md` | `<dueño>` | `<cuenta>` | las carpetas de trabajo | no | historial de versiones de la planilla |
| *(ejemplo)* Sistema de gestión | consultar saldos y cargas | `<dueño>` | `<usuario de API>` | `<módulos>` | sí | no escribe |

Ninguna conexión escribe sin la última columna completa. Una rutina usa las conexiones solo para leer.

Si una conexión se da de baja o cambia de cuenta, se actualiza la fila y se avisa en el log del área.
