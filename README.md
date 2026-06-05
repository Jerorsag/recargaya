# RecargaYa S.A.S. — Módulo de Recargas

Módulo de cálculo de recargas de celular con TDD, BDD, API REST y pruebas de carga.

## Instalación

```bash
pip install -r requirements.txt
```

## Pruebas unitarias (TDD)

```bash
# Correr pruebas unitarias
pytest tests/ -v

# Correr con reporte de cobertura
pytest tests/ --cov=recarga --cov-report=term-missing
```

## Pruebas BDD

```bash
# Correr escenarios Gherkin
pytest features/ -v
```

## Suite completa

```bash
# Unitarias + integración + BDD
pytest tests/ features/ -v
```

## API REST

```bash
# Levantar servidor en puerto 8000
uvicorn main:app --reload --port 8000
```

Endpoints:

- `POST /recarga` — body: `{"monto": int, "premium": bool}`
- `GET /health` — verifica que la API está viva

## Pruebas de carga

```bash
# Locust headless (requiere API corriendo en localhost:8000)
locust --headless -u 30 -r 5 --run-time 60s --host=http://localhost:8000 -f locustfile.py
```

## Reglas de negocio

| Monto         | Premium | Bonificación |
|---------------|---------|--------------|
| < 1.000       | —       | ValueError   |
| 1.000–9.999   | No      | 0%           |
| 10.000–29.999 | No      | 10%          |
| 30.000–50.000 | No      | 25%          |
| 10.000–29.999 | Sí      | 15%          |
| 30.000–50.000 | Sí      | 30%          |
| < 10.000      | Sí      | 0%           |
| > 50.000      | —       | ValueError   |
