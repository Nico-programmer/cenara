# Cenara: lista de tareas

Marcas: `[ ✅ ]` hecho, `[ ⭕ ]` incompleto, `[ ]` pendiente. Una sección a la vez, en orden. Solo se marca ✅ después de probarlo.

---

## 1. Preparación
- [ ✅ ] Definir el nombre: Cenara
- [ ✅ ] Revisar Cenara en la SIC (24 dic 2026): no aparece ninguna marca con ese nombre
- [ ✅ ] Revisar el dominio: `cenara.co` no aparece registrado (23 dic 2026)
- [ ✅ ] Revisar el caso SENARA en la SIC (SD2026/0045329): suena igual y es de comida
- [ ✅ ] Revisar Instagram: hay dos joyerías y una pastelería con el nombre; se sigue con Cenara
- [ ] Apartar el usuario de Instagram para Cenara
- [ ] Antes de pagar el registro de la marca, consultar con un abogado de marcas
- [ ✅ ] Logo sin fondo y favicon
- [ ✅ ] Conocer cómo trabaja un restaurante: experiencia propia con un negocio de comida
- [ ✅ ] Crear el repositorio con las carpetas `backend/` y `frontend/`
- [ ✅ ] Revisar qué versión de Django REST Framework es compatible con el Django que se va a usar
- [ ] Hacer el diseño en Claude Design y guardarlo en `design/`

## 2. Base del sistema
### Backend
- [ ✅ ] Crear el proyecto Django con `.env`, `es-co` y `America/Bogota`
- [ ] Base de datos con `DATABASE_URL`: SQLite en el PC y PostgreSQL en el servidor
- [ ] Crear las apps: users, restaurants, menu, orders, cash, inventory y reports
- [ ] Modelo de usuario propio antes de la primera migración; username siempre en minúscula
- [ ] Modelo de restaurante: nombre, enlace, logo, color principal y secundario (por defecto los de Cenara), vencimiento de la suscripción y activo
- [ ] Vista base que filtre todo por el restaurante del usuario
- [ ] Documentación automática de la API
### Frontend
- [ ✅ ] Crear el proyecto React con Vite
- [ ] Instalar Tailwind CSS y poner los colores, letras y tamaños del diseño en el tema
- [ ] Colores con variables de CSS, para que cada restaurante cambie su paleta
- [ ] Pasar `/api/` al backend con el proxy de Vite
- [ ] Un solo archivo para llamar a la API, con manejo de errores
- [ ] Rutas, menú y componentes base (botón, campo, tabla, aviso)
- [ ] Poner el favicon y los íconos en `frontend/public/`

## 3. Ingreso y seguridad
### Backend
- [ ] Rutas de la API: ingresar, salir y "quién soy" (usuario, roles y restaurante)
- [ ] Cookie de sesión con `HttpOnly`, `Secure` y `SameSite=Lax`
- [ ] Protección CSRF activa, también en el ingreso
- [ ] Permisos por rol en cada ruta
- [ ] Bloqueo tras 5 intentos y sesión de 12 horas
- [ ] Bloquear el ingreso si la suscripción venció
- [ ] Límite de peticiones en las rutas públicas
- [ ] Cerrar sesión en todos los dispositivos
- [ ] Al cambiar la contraseña, cerrar las demás sesiones
- [ ] Pedir la contraseña otra vez para anular ventas y cambiar usuarios
- [ ] Registro de acciones: quién, qué y cuándo
### Frontend
- [ ] Pantalla de ingreso
- [ ] Enviar el token CSRF en cada cambio
- [ ] Si la API responde que no hay sesión, volver al ingreso
- [ ] Menú según el rol
- [ ] Botón "Cerrar sesión en todos los dispositivos"
- [ ] Ventana para confirmar la contraseña en acciones delicadas
- [ ] No guardar datos de sesión en `localStorage`

## 4. Administración
### Backend
- [ ] Restaurantes: crear, editar e inactivar (solo superusuario)
- [ ] Sedes del restaurante, antes de mesas, pedidos y caja: se crea sola una "Principal"; la carta es del restaurante, y mesas, pedidos, caja, inventario y agotados son de cada sede
- [ ] Cada usuario trabaja en una sede de su restaurante; el administrador ve todas
- [ ] Usuarios del restaurante con sus roles
- [ ] Configuración: logo, color, dirección, horario e impuesto al consumo
- [ ] Sacar la paleta del logo con Pillow, sin IA; si es blanco y negro, ofrecer paletas listas
- [ ] Pruebas automáticas: un restaurante no puede ver datos de otro
### Frontend
- [ ] Panel del superusuario
- [ ] Pantalla de usuarios
- [ ] Pantalla de configuración
- [ ] Aviso de suscripción por vencer

## 5. Carta con QR (primera versión para mostrar)
### Backend
- [ ] Categorías y platos: nombre, descripción, precio, foto y orden
- [ ] Dos formas de tener carta: subir fotos o PDF de la carta física, o crearla en Cenara. Sin IA
- [ ] Cambiar entre una y otra sin perder lo que ya se había hecho
- [ ] Imágenes en el disco del servidor, en una carpeta por restaurante; en la base de datos solo va la ruta
- [ ] Buscar imágenes por nombre, solo entre las del mismo restaurante
- [ ] Marcar un plato como agotado
- [ ] Opciones y adiciones (término, tamaño, extra queso)
- [ ] Validar y reducir las fotos al subirlas
- [ ] Ruta pública de la carta, solo lectura
- [ ] Generar el QR del restaurante
### Frontend
- [ ] Pantalla para manejar categorías y platos
- [ ] Pantalla para subir la carta física: tomar o escoger fotos, ordenar las páginas y ver cómo queda
- [ ] Galería de imágenes con buscador, para reutilizarlas en los platos
- [ ] Subir el logo, ver la paleta que sale de él y aceptarla, escoger otro color del logo o dejar la de Cenara
- [ ] Carta pública para celular, con logo y color del restaurante
- [ ] Descargar el QR para imprimir

## 6. Mesas, pedidos y cocina
### Backend
- [ ] Mesas del restaurante
- [ ] Pedido para mesa, para llevar o domicilio
- [ ] Platos del pedido con cantidad, opciones, nota y precio congelado
- [ ] Estados: pendiente, en preparación, listo, entregado y cancelado
- [ ] Agregar platos a un pedido abierto; cancelar con motivo
### Frontend
- [ ] Mapa simple de mesas: libre u ocupada
- [ ] Tomar el pedido desde el celular con pocos toques
- [ ] Pantalla de cocina que se actualiza cada pocos segundos
- [ ] Aviso al mesero cuando el pedido está listo

## 7. Caja y ventas
### Backend
- [ ] Abrir caja con una base y cerrarla con el conteo
- [ ] Cobrar: efectivo con cambio, transferencia o tarjeta
- [ ] Permitir pago dividido
- [ ] Propina voluntaria: preguntar antes, sugerir máximo 10 % y permitir cambiarla o quitarla
- [ ] Impuesto al consumo opcional por restaurante
- [ ] Numeración interna de comprobantes
- [ ] Anular venta con motivo (solo administrador)
- [ ] Gastos pagados desde la caja
### Frontend
- [ ] Pantalla de cobro
- [ ] Tirilla de 80 mm con la nota "No es factura electrónica"
- [ ] Enviar el comprobante por WhatsApp
- [ ] Cierre de caja: esperado, contado y diferencia

## 8. Inventario
### Backend
- [ ] Insumos con unidad (unidad, gramo, mililitro) y mínimo
- [ ] Movimientos: entrada, salida, ajuste y desperdicio
- [ ] Producto simple: vender una gaseosa descuenta una gaseosa
- [ ] Receta opcional por plato
- [ ] Definir cuándo se descuenta: al enviar a cocina o al cobrar
- [ ] Descontar en una transacción con la fila bloqueada
- [ ] Proveedores y compras con costo
### Frontend
- [ ] Lista de insumos con alerta de lo que se está acabando
- [ ] Registrar compras y movimientos
- [ ] Armar la receta de un plato y ver su costo

## 9. Reportes e inicio
- [ ] Backend: ventas por día, forma de pago y mesero
- [ ] Backend: platos más vendidos y ganancia aproximada
- [ ] Backend: cierres de caja anteriores
- [ ] Backend: exportar a Excel
- [ ] Frontend: inicio según el rol
- [ ] Frontend: botones Hoy, Esta semana y Este mes
- [ ] Frontend: gráficas que se vean bien en celular

## 10. Pruebas
- [ ] Pruebas automáticas de permisos, totales, caja e inventario
- [ ] En PostgreSQL (servidor): correr las migraciones y todas las pruebas antes del piloto
- [ ] En PostgreSQL (servidor): dos personas cobrando el mismo pedido a la vez; solo se cobra una vez
- [ ] Probar cada rol en celular, tablet y computador
- [ ] Probar qué pasa si se cae el internet a mitad de un pedido
- [ ] Revisión de seguridad
- [ ] Restaurante piloto durante una semana

## 11. Despliegue (Contabo, junto a Codice)
- [ ✅ ] Revisar si el VPS alcanza: 4 núcleos, 8 GB de RAM y 100 GB de disco
- [ ] Revisar cuánta memoria y disco usa hoy Codice (`free -h` y `df -h /`)
- [ ] Crear un snapshot en Contabo justo antes de instalar
- [ ] Dominio propio con HTTPS
- [ ] Servicio, base de datos y usuario separados de Codice
- [ ] React: compilar con Vite y publicar la carpeta con nginx
- [ ] nginx: `/api/` va a Django y las demás rutas a React; no guardar en caché `index.html`
- [ ] Django: agregar el dominio a `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS`
- [ ] API: responder con `Cache-Control: private, no-store`
- [ ] Bloqueo por intentos: leer la IP real detrás de nginx, como en Codice
- [ ] Estáticos del panel de administración de Django: `collectstatic` y nginx
- [ ] Guardar las fotos e incluirlas en las copias de seguridad
- [ ] Copias cada noche y probar restaurarlas
- [ ] Comando para actualizar
- [ ] Lanzamiento

## 12. Ideas para después
- [ ] Pasar las imágenes a un almacenamiento aparte si el disco se queda corto
- [ ] Factura electrónica
- [ ] Que el cliente pida desde el QR
- [ ] Cobro automático de la suscripción
- [ ] Aplicación para celular (ahí se vuelve a evaluar el uso de tokens)

## Por resolver
- [ ] Preguntarle al contador qué comprobante debe entregar un restaurante pequeño y desde cuándo está obligado a facturar electrónicamente
- [ ] Definir cuánto se cobra y si habrá planes (idea: básico con la carta en foto y QR; completo con pedidos, caja e inventario)
