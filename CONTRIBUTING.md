# Cómo contribuir a Mango Marketing AI

¡Gracias por tu interés en contribuir! Este proyecto está en una etapa temprana (v0.x), así que cualquier ayuda cuenta: reportes de bugs, documentación, pruebas o código.

## Antes de empezar

- Revisa los [issues abiertos](https://github.com/Mtn2025/mango-marketing-ai/issues) para ver si alguien ya está trabajando en lo mismo.
- Para cambios grandes, abre primero un issue y platiquemos el enfoque.

## Entorno de desarrollo

Necesitas Python 3.11, Node.js 20 y PostgreSQL 15 (o Docker).

### 1. Fork y clone

```bash
git clone https://github.com/<tu-usuario>/mango-marketing-ai.git
cd mango-marketing-ai
```

### 2. Variables de entorno

```bash
cp .env.example .env
```

`ENCRYPTION_KEY` es obligatoria. Genera una con:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

### 3. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 4. Frontend

```bash
cd frontend
npm ci
npm run dev
```

Con Docker, todo lo anterior se reemplaza con `docker compose up --build`. Más detalles en [SETUP.md](SETUP.md).

## Antes de abrir un Pull Request

Estas son las mismas verificaciones que corre el CI. Asegúrate de que pasen:

```bash
# Frontend
cd frontend
npm run lint
npm run build

# Backend
cd backend
python -m compileall -q app
```

> El proyecto todavía no tiene pruebas automatizadas. Si agregas pruebas (`pytest` para el backend), ¡son muy bienvenidas!

## Flujo de trabajo

1. Crea una rama desde `main`: `git checkout -b feat/nombre-corto`
2. Haz commits pequeños y descriptivos.
3. Sube tu rama y abre un Pull Request llenando la plantilla.

### Mensajes de commit

Usamos [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/), con mensajes en español:

- `feat:` nueva funcionalidad
- `fix:` corrección de un bug
- `docs:` documentación
- `refactor:` cambio de código sin cambiar el comportamiento
- `test:` pruebas
- `chore:` mantenimiento (dependencias, CI, configuración)

### Estilo de código

- **Python:** PEP 8.
- **TypeScript/React:** la configuración de ESLint del repo (`frontend/.eslintrc.cjs`).

## Reportar bugs y proponer mejoras

Usa las [plantillas de issues](https://github.com/Mtn2025/mango-marketing-ai/issues/new/choose). Para bugs, incluye los pasos para reproducirlo, qué esperabas y qué pasó.

**No publiques API keys ni datos sensibles** en issues, logs o capturas de pantalla.

## Licencia

Al contribuir, aceptas que tu código se publique bajo la [licencia MIT](LICENSE) del proyecto.
