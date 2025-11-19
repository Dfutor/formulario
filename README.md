## Ejemplo de petición protegida (PowerShell)

```powershell
$token = "<TOKEN_AQUI>"
$headers = @{ Authorization = "Bearer $token" }
Invoke-RestMethod -Uri "http://localhost:5000/api/passwords" -Headers $headers
```

## Ejemplo de petición protegida (JavaScript)

```js
// fetch
fetch('/api/passwords', {
	headers: { Authorization: `Bearer ${token}` }
})

// axios
axios.get('/api/passwords', {
	headers: { Authorization: `Bearer ${token}` }
})
```

# Proyecto (backend Flask + frontend Vite + Vue)

Este repositorio contiene un backend en Flask y un frontend en Vue (Vite).

Instrucciones para desarrollo en Windows (PowerShell)

1) Backend (Python / Flask)

```powershell
# situarse en la carpeta backend
cd C:\Users\bryan\u\DAp\formulario\backend

# (opcional) crear entorno virtual
python -m venv .venv
venv\Scripts\activate


# instalar dependencias del backend
pip install -r requirements.txt

# (opcional) definir variables de entorno
# En PowerShell, por ejemplo:
$env:JWT_SECRET_KEY='tu-secreto-jwt'
$env:FRONTEND_ORIGINS='http://localhost:5173'

# arrancar backend
python app.py
```

El backend estará en http://localhost:5000 y expone endpoints bajo `/api` (p. ej. `/api/auth/login`).

2) Frontend (Node / Vite / Vue)

```powershell
cd C:\Users\bryan\u\DAp\formulario\frontend

# instalar dependencias (si no lo hiciste ya)
npm install

# arrancar servidor de desarrollo
npm run dev
```

El dev-server de Vite tiene un proxy configurado para redirigir `/api` a `http://localhost:5000`, así que llamadas desde el frontend a `/api/...` irán al backend sin CORS en desarrollo.

Notas y recomendaciones
- Usa HTTPS y no expongas claves en repositorios. Para producción, configura orígenes concretos y no uses `*` en CORS.
- Tokens JWT: la app ya implementa creación/verificación básica. Considera usar tokens de corta duración y refresh tokens para sesiones largas.
- Para desplegar en producción, usa un WSGI como gunicorn/uvicorn y un servidor de frontend estático (o build del frontend).

Si quieres, puedo:
- Añadir un `docker-compose.yml` para levantar frontend+backend juntos.
- Añadir un script para crear un admin por defecto o migraciones (Flask-Migrate).
- Pinchar versiones exactas en los requirements o añadir CI que corra tests y lint.