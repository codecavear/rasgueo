# Rasgueo · ficha de tienda (fuente de verdad: este archivo)

Idioma principal: español (es-419 en Google Play, es-MX en App Store). Cuenta: codeCave.

## Datos
- Nombre: **Rasgueo**
- Id (Android y iOS): `ar.codecave.rasgueo`
- Categoría: Música y audio (Play) · Música (App Store)
- Precio: gratis, sin compras dentro de la app, sin anuncios
- Privacidad: https://rasgueo.codecave.ar/privacidad.html
- Soporte: https://rasgueo.codecave.ar/soporte.html
- Contacto: hola@codecave.ar
- Web: https://rasgueo.codecave.ar
- Acceso para revisión: no tiene login (Play > App access: "All functionality is available without special access")

## Descripción breve (Play, máx. 80)
Hojas de acordes de guitarra para llenar con el lápiz y practicar cada canción.

## Subtítulo (App Store, máx. 30)
Acordes a mano para practicar

## Descripción completa (Play máx. 4000 · App Store máx. 4000)
Rasgueo es tu cuaderno de acordes de guitarra. Una hoja por canción, con diagramas en blanco para llenar con el lápiz de tu tablet o con el dedo, como en la clase, pero ordenado y siempre a mano.

CÓMO SE USA
• Creá una hoja por canción con 6, 9, 12 o 16 acordes.
• Tocá una cuerda en un traste y elegí el dedo: 1, 2, 3 o 4.
• Marcá cuerdas al aire (O) o que no suenan (X).
• Agregá la cejilla arrastrando sobre el traste.
• Escribí con el lápiz el nombre del acorde, el traste, el capo y las notas: Rasgueo lo pasa a letra de imprenta.
• Copiá un acorde a otro cuadrito en dos toques.

MODO PRÁCTICA
Tocá Practicar y la hoja queda bloqueada, así no marcás nada sin querer mientras tocás. Ves el acorde actual en grande y la progresión completa, y pasás al siguiente con un botón, tocando la hoja, con el teclado o con un pedal.

PENSADA PARA EL LÁPIZ
El lápiz escribe y la palma no mancha. Con los dedos movés la hoja y hacés zoom. La goma del lápiz borra. Si no tenés lápiz, activá dibujar con el dedo.

TUS CANCIONES SON TUYAS
Todo se guarda en tu equipo: sin cuentas, sin anuncios, sin rastreo. Funciona sin internet. Hacé un backup cuando quieras y pasalo a otro equipo. También podés guardar cada hoja como imagen para mandársela a tu profe.

## Novedades v1.0.0
Primera versión de Rasgueo.

## Palabras clave (App Store, máx. 100, separadas por coma)
acordes,guitarra,cuaderno,diagramas,lapiz,practica,clases,cancionero,cejilla,ukelele

## Formularios (respuestas preparadas)
- Play > Data safety: recopila "Otras acciones del usuario > Otro contenido generado por el usuario" SOLO si se considera el envío de trazos a Google Input Tools: se transmite para procesar (conversión a texto), no se guarda, no se comparte para otros fines, opcional (el usuario lo apaga en el menú), cifrado en tránsito (HTTPS). Sin datos personales, sin cuenta, sin borrado necesario (nada se guarda en servidores).
- Play > Ads: no contiene anuncios.
- Play > Content rating: utilidad/productividad, sin violencia, sin contenido de usuarios compartido, sin compras.
- Play > Target audience: 13+ (no dirigida a niños).
- Apple > App Privacy: "Datos no recopilados" salvo que Apple considere el envío de trazos; si pregunta: User Content > Other User Content, no vinculado a la identidad, no usado para rastreo, propósito: funcionalidad de la app.
- Apple > Export compliance: ITSAppUsesNonExemptEncryption = false (ya en Info.plist).
- Apple > Notas para la revisión: "Rasgueo no requiere cuenta. Para probar: crear una hoja (Nueva canción), tocar una cuerda para poner un dedo, escribir con el Apple Pencil el nombre del acorde y tocar Practicar. Funciona sin conexión; la conversión de letra manuscrita a texto usa internet."

## Capturas
- Generar: `python mobile/store/tools/make_config.py`, `npm run build`, y desde la raíz del repo con la skill `codecave:media-store-screenshots`: `capture.mjs --web dist` (con `--config mobile/store/screenshots.json` y con `screenshots-ipad.json`), después `render.mjs --config mobile/store/screenshots.json`.
- Play: `screenshots/play/1080x1920/` (teléfono) y `screenshots/play/1024x500/feature.png` (imagen destacada).
- App Store: `screenshots/apple/1320x2868/` (iPhone 6.9") y `screenshots/apple/2064x2752/` (iPad 13"; son las capturas crudas `raw/es-419/ipad-*`, sin marco, copiadas tal cual).
- Las canciones de las capturas son inventadas (se cargan con la clave `rasgueo:seed` de localStorage, ver `src/main.tsx`).
