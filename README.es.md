# ARA 1466 — Space Careers Compass

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Encuentra tu órbita en el sector espacial.

Una brújula local para carreras espaciales: valora tus habilidades (0–5) y clasifica ocho caminos reales del sector espacial — astrofísica, ingeniería aeroespacial, operaciones de misión, datos espaciales, astrobiología, sistemas de satélites, comunicación científica y política espacial — con puntuación de afinidad, las brechas exactas por cerrar y un plan de estudios para la mejor órbita.

![captura](assets/print.png)

![gráfico](assets/grafico.svg)

## Cómo ejecutar

```sh
make demo
make serve   # http://127.0.0.1:14660
./bin/ara1466 plan exemplo/profile.json
./bin/ara1466 grafico assets/grafico.svg
./bin/ara1466 --version
```

La interfaz web está completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada en `localStorage`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1466","porta":14660}`
- `GET /api/demo` → JSON de la demostración determinista sin conexión
- `POST /api/plan` → mismo análisis que la CLI, JSON de entrada/salida

## Ejemplo

Entrada: `exemplo/profile.json`. Resultado principal de la demostración: `Aerospace Engineering · 100/100`.

## Pruebas

```sh
make check
```

Las pruebas cubren el núcleo, los tres idiomas de la interfaz (mismas claves i18n en EN/PT/ES), los tres README y el gráfico determinista.

## Privacidad y límites honestos

Local y privado: escucha solo en `127.0.0.1:14660`, solo biblioteca estándar, cero dependencias, sin nube, sin telemetría, sin red externa. Es una ayuda de planificación, no asesoramiento profesional; verifica los detalles del mundo real (carreras, seguridad infantil, condiciones de observación, lugares) con personas cualificadas y fuentes oficiales.

## Licencia

MIT © 2026 allyxzs
