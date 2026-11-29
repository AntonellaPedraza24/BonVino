# BonVino

**Trabajo Práctico Integrador de Aplicación — UTN-FRC — Diseño de Sistemas de Información**

BonVino es un proyecto desarrollado como parte del Trabajo Práctico Integrador de la Facultad Regional Córdoba de la Universidad Tecnológica Nacional (UTN-FRC).

## Descripción del proyecto

BonVino es una aplicación orientada a la gestión y actualización de vinos de bodegas. En su alcance actual, permite consultar las bodegas almacenadas, identificar cuáles deben actualizarse y procesar los vinos asociados.

El sistema compara la información recibida con los vinos existentes para actualizar los datos conocidos y registrar los vinos nuevos. También identifica a los enófilos que siguen a cada bodega y genera una notificación interna mediante el patrón Observer.

## Funcionalidades implementadas

- Carga de entidades desde una base de datos SQLite.
- Detección de bodegas pendientes de actualización según su período de actualización y fecha de última modificación.
- Selección de una bodega para procesar.
- Obtención simulada de los datos de sus vinos.
- Comparación de los vinos recibidos con los existentes.
- Actualización de vinos conocidos y creación de vinos nuevos.
- Identificación de los enófilos seguidores de la bodega.
- Generación de notificaciones internas.
- Visualización de los vinos creados y actualizados en tablas.

> **Nota sobre el alcance:** La versión actual se centra en el caso de uso de importar o actualizar los vinos de una bodega. Las reseñas, recomendaciones, eventos, perfiles de usuario y demás funciones mencionadas en la descripción original no están implementadas.

## Tecnologías utilizadas

- **Python**
- **PyQt6** para la interfaz gráfica.
- **SQLAlchemy** como ORM.
- **SQLite** como base de datos.
- **python-dateutil** para cálculos de fechas.
- Archivos **CSV** para datos de ejemplo.

La actualización utiliza datos simulados definidos en el código; no se conecta a una API externa. Las notificaciones también son internas y se simulan en la aplicación.

## Organización del proyecto

- `main.py`: punto de entrada de la aplicación.
- `Interfaz/`: interfaz gráfica desarrollada con PyQt6.
- `Controlador/`: coordinación del caso de uso.
- `Modelo/`: entidades y lógica del dominio.
- `Persistencia/`: configuración de la base de datos, entidades ORM y conversiones.

La lógica principal del proceso de actualización se encuentra en `gestorImportarActualizacion.py`.
