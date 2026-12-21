# Tienda modular

Prototipo de tienda y gestión para cafeterías, bares, restaurantes, salones de pool y otros comercios.

> Contanos quién sos y te ayudamos a mostrarte, gestionar tus ideas y organizar tus propuestas.

## Cómo abrirlo

Abrí `index.html` en el navegador. No necesita instalación ni servidor. Los datos se guardan en ese navegador (`localStorage`) y los que trae son de ejemplo.

## Módulos

| Módulo | Qué hace | Tipo |
|---|---|---|
| Productos | Catálogo, precios y costos | Base |
| Ventas | Mostrador, pedidos y cobros | Base |
| Vidriera | Cara pública y pedidos online | Opcional |
| Mesas | Consumos por mesa y cobro por hora | Opcional |
| Stock | Existencias, mínimos y movimientos | Opcional |
| Compras | Pedidos a proveedores | Opcional |
| Remitos | Entradas y salidas de mercadería | Opcional |
| Propuestas | De la idea al producto publicado | Opcional |

## Eventos

Los módulos no se llaman entre sí: emiten eventos y cada módulo activo los escucha. Apagar uno no borra sus datos.

| Evento | Quién escucha |
|---|---|
| `venta.cobrada` | Stock descuenta |
| `venta.anulada` | Stock devuelve |
| `mesa.cerrada` | Ventas crea la venta |
| `pedido.web` | Ventas deja el pedido a cobrar |
| `compra.recibida` | Productos actualiza costos; Remitos genera la entrada (si está apagado, Stock suma directo) |
| `remito.confirmado` | Stock mueve existencias |
| `remito.anulado` | Stock revierte |
| `stock.bajo` | Compras sugiere la reposición |
| `propuesta.publicada` | Productos crea el producto |

## Pendiente

- Licencia SaaS: hoy está simulada en el navegador. Tiene que validarla el servidor en cada operación.
- Base de datos, usuarios y separación entre negocios.
- Facturación con ARCA. Los remitos son documentos internos, no fiscales.

## Pruebas

```
pip install playwright && playwright install chromium
python tests/flujos.py
```
