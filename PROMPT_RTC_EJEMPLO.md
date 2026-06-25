[ROL]
Actua como un Desarrollador Fullstack Senior (FastAPI + Frontend Specialist) con un ojo agudo para el diseno UI/UX limpio y profesional. Tienes acceso a CONTEXT.md y BACKEND.md. Debes usar el ABM de Usuarios actual como base arquitectonica (Router -> Service -> Repository -> Model -> Schema), aplicado ahora al Mundial 2026.

[TAREA]
Implementa de forma integral el sistema del Mundial 2026:
1. Backend: Crea el ABM de Equipos y Jugadores (relacionados). Implementa el endpoint `POST /simulator/run` que procese el torneo completo (8 grupos de 4 equipos, Octavos, Cuartos, Semis y Final).
2. Logica: Usa la libreria `random` para los goles. Si no hay datos, autogenera exactamente 32 equipos y sus jugadores para asegurar que la estructura del torneo sea consistente.
3. Frontend: Crea una interfaz integrada al backend usando HTML5, JavaScript (Fetch API), Bootstrap 5 para el layout y CSS personalizado.

[CRITERIO]
- Diseno sobrio, elegante y alineado a una estetica FIFA.
- Arquitectura por capas.
- Backend capaz de servir el frontend.
- Simulacion con exactamente 32 equipos.
- Codigo completo, sin placeholders, listo para ejecutar en local con SQLite in-memory.
