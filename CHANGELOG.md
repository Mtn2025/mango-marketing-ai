# Mango Marketing AI - Changelog

Todos los cambios notables en este proyecto se documentan aquí.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/)
y el proyecto sigue [Semantic Versioning](https://semver.org/lang/es/).
Mientras la versión sea 0.x, la API puede cambiar sin aviso.

## [Unreleased]

## [0.1.0] - 2026-12-05

Primera versión publicada.

### Added
- Backend con FastAPI y PostgreSQL: generación de copy con LLM (Gemini, Groq), generación y composición de imágenes, productos, historial y exportación.
- Frontend con React, Vite, TypeScript y Tailwind CSS: formulario de producto, generador de copy, historial, tips, carga y vista previa de imágenes, panel de exportación y botones para compartir.
- Plantillas de copy e imagen, e internacionalización (es-MX, en).
- Docker Compose para desarrollo y producción, y migraciones con Alembic.
- CI con GitHub Actions: lint y build del frontend, compilación y verificación de arranque del backend.
- Configuración de ESLint para el frontend.
- Plantillas de issues y de Pull Request.

### Changed
- `CONTRIBUTING.md` reescrito con los pasos reales de instalación y verificación.
- `ENCRYPTION_KEY` ahora es obligatoria: la app no arranca sin ella (antes se generaba una clave aleatoria en cada arranque).

### Removed
- Dependencias sin uso en el código: `python-jose`, `passlib`, `azure-identity`, `google-cloud-aiplatform` (backend) y `react-router-dom`, `zod` (frontend).

### Fixed
- Errores de tipos que impedían el build del frontend.
- Conflicto de la columna `metadata` con SQLAlchemy en el modelo `History` (ahora `request_metadata`).

### Security
- Se reactivó el cifrado de las API keys guardadas en la base de datos (Fernet). Las keys guardadas en texto plano por versiones anteriores se siguen leyendo y quedan cifradas al volver a guardar la configuración.
- Dependencias actualizadas a versiones con parches de seguridad: `fastapi` 0.109.1, `python-multipart` 0.0.31, `cryptography` 50.0.0, `Pillow` 10.3.0, `python-dotenv` 1.2.2, y `axios`, `follow-redirects` y `form-data` en el frontend.

### Problemas conocidos
- Quedan avisos de seguridad que requieren saltos de versión mayor: `Pillow` (12.x+), `starlette` (vía `fastapi`), `protobuf` (vía `google-generativeai`) e `i18next` (26.x+).
- El proyecto aún no tiene pruebas automatizadas.

[Unreleased]: https://github.com/Mtn2025/mango-marketing-ai/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Mtn2025/mango-marketing-ai/releases/tag/v0.1.0
