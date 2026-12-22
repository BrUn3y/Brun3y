# Prompt para el agente que actualiza Strava

> Actualiza **Personal Fitness Log** del perfil `BrUn3y/Brun3y` usando el workflow existente **Update Profile**, con la opción `strava_only=true`. El workflow regenera `assets/strava-widget.svg` y `assets/strava-pr-{5k,10k,21k}.svg` con los scripts versionados y los secretos ya configurados en GitHub Actions.
>
> Conserva el diseño Monolith y el orden: últimas seis actividades públicas, de más reciente a más antigua, seguidas por los tres mejores tiempos de carrera en cada categoría. Todas las métricas deben proceder de Strava. Muestra los datos faltantes como no disponibles; no inventes tiempos, ritmos, pulsaciones, calorías ni distancias. No publiques actividades privadas, rutas, ubicaciones, IDs de actividad, respuestas crudas de la API ni credenciales. Si falla la consulta, conserva el último snapshot válido.
>
> Verifica el resultado en el README público. No edites a mano los SVG generados ni restaures el diseño anterior. Si necesitas cambiar el diseño, edita `strava_log_style.py` o los generadores; si cambias texto de la sección, edita `readme.source.md`. Conserva los campos y posiciones de texto de `assets/strava-widget.svg`: el sitio `brun3y.github.io` lee los tipos `[RUN]` / `[WALK]` / `[RIDE]` / `[WORKOUT]` en `x=24`, las fechas en `x=24, y+18` y las métricas en `x=500`, `650`, `800` y `1000`.
