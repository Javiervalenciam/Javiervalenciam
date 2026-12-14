# Mantenimiento del perfil

El README usa imágenes locales con texto alternativo. Las tarjetas de 366 px se acomodan según el ancho disponible. Los SVG tienen su propio fondo para que el contraste sea estable en ambos temas.

## Regenerar con Python 3.12 o posterior

- Ejecuta `python scripts/build_assets.py` para generar la portada, los proyectos y los botones. Mantén los enlaces y textos alternativos de `README.md` sincronizados con `PROJECTS`.
- Ejecuta `python scripts/github_stats.py` sin `GH_TOKEN` para redibujar los gráficos desde `data/github-stats.json`. Con la variable definida, el script consulta las API antes de dibujar.
- La paleta y los reflejos se comparten en `scripts/svgkit.py`. Solo se usa la biblioteca estándar.

## Datos

[Actualizar estadísticas del perfil](https://github.com/Javiervalenciam/Javiervalenciam/actions/workflows/profile-stats.yml) se ejecuta a las 11 UTC y admite ejecución manual. Usa el token automático de Actions. Un error de consulta o validación interrumpe la publicación y deja intactos los últimos gráficos publicados.

- GitHub REST proporciona repositorios públicos de la cuenta y estrellas. Los sitios web cuentan el campo homepage informado, sin comprobar despliegues. Se excluyen los forks de sitios y lenguajes. Los porcentajes se calculan por bytes.
- GitHub GraphQL proporciona el calendario anual de contribuciones. Las filas van de domingo a sábado y el color agrupa los días activos por cuartiles.
- GitHub Readme Streak Stats proporciona el total histórico y las rachas actual y máxima en días. El generador extrae solo los valores del SVG en español y comprueba sus etiquetas.
