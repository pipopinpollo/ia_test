# Simulador Mundial 2026 — Frontend

## Stack
- HTML5 semantico
- Tailwind CSS (framework de estilos)
- Vanilla JavaScript (ES6+)
- Bootstrap 5.3 (solo para el grid y componentes)

## Estructura del Frontend
Single Page Application. Todo vive en `static/index.html`.

## Flujo de la aplicacion

1. **Al cargar la pagina:** Se llama a `loadTeams()` que fetchea `GET /api/teams/` y renderiza los equipos en `#groupsContainer`.

2. **Click en "Simular Mundial":** Se llama a `runSimulation()` que hace `POST /api/simulator/` y:
   - Renderiza el bracket en `#resultsContainer`
   - Renderiza el dashboard en `#statsContainer`
   - El dashboard se carga ANTES que el bracket

3. **Dashboard:** Se llama a `showDashboard()` que fetchea `GET /dashboard/metrics` y muestra:
   - Campeon (icono trofeo)
   - Maximo goleador (icono balon)
   - Promedio de goles por partido
   - Total de goles

## Bracket (Fase Eliminatoria)
El bracket se renderiza con SVG y Canvas para generar la estructura visual de arbol del torneo. Las conexiones entre rondas se dibujan dinamicamente con elementos `<path>` de SVG.

Las clases CSS usan `col-4` para la grilla responsive (4 columnas en desktop).

## Formato de datos de la API
- Los nombres de equipos llegan como strings
- Los goles llegan como strings (ej: "2", "3")
- Los IDs llegan como integers

## IDs importantes en el DOM
- `#groupsContainer` — Contenedor de equipos/grupos
- `#resultsContainer` — Contenedor de resultados del torneo
- `#statsContainer` — Contenedor del dashboard
- `#spinner` — Overlay de carga
- `#btnSimular` — Boton de simulacion

## Funciones clave del frontend
| Funcion       | Se llama cuando       | Que hace                         |
|---------------|----------------------|----------------------------------|
| loadTeams()   | Al cargar la pagina  | Carga y muestra los equipos      |
| runSimulation()| Click simular       | Ejecuta la simulacion            |
| showDashboard()| Tras simular        | Muestra las metricas del dashboard|
| mostrarResultados()| Tras simular    | Renderiza el bracket del torneo  |
