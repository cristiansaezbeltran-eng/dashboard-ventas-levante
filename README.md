# Dashboard de Ventas - División de Vinos Levante

Dashboard interactivo para visualización y análisis de ventas de las bodegas:
- Bodegas Cillar de Silos
- Dominio del Pidio  
- Grandes Pagos Gallegos

## Características

✅ Visualización de ventas y facturación en tiempo real  
✅ Filtros en cascada (Oficina, Vendedor, Destinatario, Proveedor, Material)  
✅ Gráficos de cumplimiento de objetivos  
✅ TOP 10 vendedores y destinatarios  
✅ Tablas de cumplimiento por bodega y material  
✅ Carga de archivos Excel para actualización semanal  
✅ Fecha de actualización dinámica  

## Tecnologías

- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Gráficos:** Chart.js
- **Procesamiento Excel:** SheetJS (xlsx.js)
- **Servidor:** Gunicorn
- **Hosting:** Render.com

## Estructura del Proyecto

```
dashboard-render/
├── main.py                 # Servidor Flask
├── requirements.txt        # Dependencias Python
├── render.yaml            # Configuración de Render
├── static/
│   ├── index.html         # Dashboard principal
│   └── dashboard_data.json # Datos del dashboard
└── README.md              # Este archivo
```

## Despliegue en Render.com

Este proyecto está configurado para desplegarse automáticamente en Render.com.

### URL del Dashboard:
```
https://dashboard-ventas-levante.onrender.com
```

## Actualización Semanal

1. Abrir el dashboard
2. Clic en "📁 Cargar Nuevo Excel"
3. Seleccionar archivo Excel (con fecha en celda A1)
4. Esperar confirmación: "✅ X registros guardados permanentemente"
5. Verificar que la fecha se actualizó

## Formato del Excel

El archivo Excel debe tener:
- **Celda A1:** Fecha de actualización (ej: "21/10/2025")
- **Fila 6:** Encabezados de columnas
- **Columnas requeridas:**
  - Oficina
  - Vendedor
  - Destinatario
  - Proveedor
  - Material
  - Código Material
  - Litros
  - Objetivo Litros
  - Importe (€)
  - Objetivo Importe (€)

## Soporte

Para problemas o preguntas, contactar al administrador del sistema.

---

**Versión:** 3.0  
**Última actualización:** Noviembre 2025

