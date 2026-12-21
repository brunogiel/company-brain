# solo-dueño · personas y permisos

Esta carpeta la abre **solo el dueño de la base**. En el Drive va con acceso limitado: el resto del
equipo no la ve.

| Archivo | Qué es |
|---|---|
| `personas.md` | Quién es quién: nombre, rol, qué puede hacer en cada área y qué rutinas tiene a cargo |
| `personas.html` | La misma vista, para mirarla en el navegador |

Los dos los arma la skill `mapa` con `mapa.py --personas`, a partir de la tabla de personas de
`9. Sistema/working-preferences.md` y de la tabla «Quién tiene acceso» de cada área. No se editan a mano:
se cambian las tablas de origen y se vuelve a correr.

**Sin datos personales:** solo nombre, rol y permisos. Nada de documentos, teléfonos ni sueldos.

**Claude no lee esta carpeta** si quien pide no es el dueño, y nunca la nombra en el registro de corridas.
