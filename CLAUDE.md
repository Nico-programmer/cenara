# Cenara: contexto para Claude

Lee este archivo y `TODO.md` antes de responder. Lo que diga el código manda sobre estos archivos.

## El proyecto
- **Cenara:** SaaS para restaurantes de barrio en Colombia: carta con QR, pedidos, caja e inventario.
- Muchos restaurantes usan el mismo sistema; cada uno ve solo lo suyo.
- Pesos colombianos. Sin factura electrónica por ahora.
- Se diseña primero para celular.

## Decisiones
- **Backend:** Django + Django REST Framework, en `backend/`.
- **Frontend:** React + TypeScript + Vite + Tailwind CSS, en `frontend/`. El HTML se escribe dentro de los componentes de React (TSX), no en plantillas de Django.
- **Base de datos:** SQLite en desarrollo y PostgreSQL en el servidor, con `DATABASE_URL` en el `.env`. Sin `DATABASE_URL`, usa SQLite. No usar funciones que solo existan en PostgreSQL.
- **PC de desarrollo:** tiene 4 GB de RAM. No proponer Docker, PostgreSQL local ni herramientas pesadas.
- **Ingreso:** sesión de Django con cookie. **No usar JWT.**
- **Dominio:** la página y la API van en el mismo dominio; la API en `/api/`. En desarrollo, el proxy de Vite pasa `/api/` a Django. No hace falta CORS.
- **Servidor:** el VPS de Contabo donde ya está Codice (4 núcleos, 8 GB de RAM, 100 GB de disco). Cenara tiene su propia base de datos, usuario y servicio. No tocar nada de Codice.
- **Apps:** users, restaurants, menu, orders, cash, inventory y reports.

## Estilo y marca
- Nombre: Cenara, inventado a partir del latín *cena* y *cenare* ("cenar").
- Estilo sencillo y moderno. El diseño se hace en Claude Design y se guarda en `design/`: seguirlo.
- Colores del logo de Cenara: morado `#5F2BC9`, azul `#0A7CC4` y texto `#1A1B38`.
- El logo de Cenara sale en el ingreso, el panel del superusuario y la página de venta. El favicon está en `frontend/public/`.
- Cada restaurante ve su propio logo y escoge su paleta, en la carta y en el panel.
- La letra cambia sola a clara u oscura para que siempre se lea.
- Los colores de los estados (listo, por cobrar, agotado, error) son fijos en todos los restaurantes.

## Reglas del frontend
- **Responsive:** primero celular (360 px), luego tablet y computador con `md:` y `lg:`. Nada se sale de la pantalla hacia los lados.
- **Solo Tailwind.** Nada de estilos sueltos con `style=""` ni otra librería de CSS. Única excepción: poner los colores del restaurante en las variables.
- **Componentes reutilizables:** botón, campo, tabla, aviso y ventana van en `frontend/src/components/`. Antes de crear uno, revisar si ya existe.
- **Colores por nombre, no a mano:** definir `primary`, `on-primary`, `surface`, `ready`, `to-pay`, `sold-out` y `error` en el tema de Tailwind con variables de CSS. Así cada restaurante cambia su paleta sin tocar las pantallas.
- No armar nombres de clases por partes (`bg-${color}-500`): Tailwind no los encuentra y salen sin estilo.
- Botones de mínimo 44 px de alto y casillas con letra de mínimo 16 px, para que el iPhone no haga zoom.
- Cada pantalla tiene su estado vacío, cargando y con error.
- Revisar cada pantalla en 360, 768 y 1280 px antes de darla por terminada.

## La carta
- El restaurante escoge: subir fotos o PDF de su carta física, o crearla en Cenara. **Sin IA.**
- La carta en foto solo se muestra. Para pedidos, agotados e inventario hay que crear los platos.
- Las imágenes van en el disco del servidor, una carpeta por restaurante; en la base de datos solo va la ruta.

## Cómo trabajamos
- **El usuario escribe el Python:** modelos, serializers, servicios, vistas, URLs y settings. Claude le pasa el código por partes, revisa lo que pegó y dice qué está mal, en qué archivo y línea.
- **El frontend se hace entre los dos:** el usuario quiere aprender React + TypeScript. Claude explica cómo funciona cada parte y hace las pantallas y Tailwind; el usuario ayuda, sobre todo con las peticiones a la API (Claude le pasa el código por partes y lo revisa).
- Si el usuario dice "hazlo tú", Claude hace ese cambio.
- Las migraciones las corre el usuario.
- Antes de decir qué sigue, leer `TODO.md`. Es una guía, no una camisa de fuerza: el usuario decide el orden y qué se cambia. Si falta algo, se agrega.
- Una tarea se marca `[ ✅ ]` solo después de que el usuario la prueba.
- Al terminar algo: marcar el TODO y dar el nombre del commit en inglés (`feat:`, `fix:`, `chore:`).
- Ir módulo por módulo: primero la API, luego su pantalla, probar y seguir.

## Cómo hablarle
- Español de Colombia, tono cercano ("parce").
- Respuestas cortas, un paso a la vez y sin tecnicismos. Lo técnico, con un ejemplo de la vida diaria.
- Nunca pedir ni mostrar contraseñas, llaves o tokens.

## Reglas del código
- Código en inglés; lo que ve el usuario, en español.
- Vistas basadas en clases.
- Todo registro pertenece a un restaurante y toda consulta se filtra por el restaurante del usuario. Lo de otro restaurante da 404.
- Los registros se inactivan, nunca se eliminan. Las ventas se anulan con motivo.
- El precio se congela en el pedido. Los totales los calcula siempre el backend.
- Todo cambio de existencias pasa por `services.py`, en una transacción y con la fila bloqueada.
- Las reglas se aplican en el backend; la pantalla solo ayuda.

## Seguridad
- Cookie de sesión con `HttpOnly`, `Secure` (en producción) y `SameSite=Lax`. Dura 12 horas.
- CSRF activo, también en el ingreso. React envía el token en cada cambio.
- Nada de sesión en `localStorage`.
- Bloqueo tras 5 intentos de ingreso.
- Cada ruta revisa sesión y rol.
- La API responde con `Cache-Control: private, no-store`, menos la carta pública.
- Solo el ORM de Django; nada de SQL armado a mano.
- Secretos solo en `.env`: nunca en GitHub ni en React, porque todo lo que va en React lo puede ver cualquiera.
- Pedir la contraseña otra vez para anular ventas y cambiar usuarios.
- Registrar quién hizo qué y cuándo en las acciones delicadas.

## Roles
Una persona puede tener varios roles.

| Rol | Qué hace |
| --- | --- |
| Superusuario | Dueño de la plataforma: crea restaurantes y maneja suscripciones |
| Administrador | Todo dentro de su restaurante; único que anula ventas |
| Cajero | Cobra, abre y cierra caja, y toma pedidos |
| Mesero | Toma pedidos y ve sus mesas |
| Cocina | Ve los pedidos y marca cuándo están listos |
| Cliente | Ve la carta con el QR, sin cuenta |
