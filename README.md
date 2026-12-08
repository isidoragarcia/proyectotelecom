# Simulador de un Enlace de Telecomunicaciones con Enrutamiento

Proyecto semestral del curso **EL4203 Programación Avanzada**, Departamento de Ingeniería Eléctrica, Universidad de Chile (Primavera 2026).

Simulador en Python, orientado a objetos, que modela el envío de paquetes desde un **transmisor** hasta un **receptor**, pasando por **canales** que atenúan la señal y le suman ruido térmico, y por **enrutadores** que deciden el siguiente salto. La capa física trabaja sobre señales muestreadas con NumPy, sin ciclos `for`.

Topología simulada: `TX → R1 → R2 → R3 → RX`, con cuatro canales de igual largo.

## Componentes (paquete `telecom/`)

| Módulo | Contenido |
|---|---|
| `componente.py` | `ComponenteEnlace`: clase base con el identificador de cada componente. |
| `senal.py` | `Señal`: potencia, ruido acumulado, datos del paquete y la onda muestreada (arreglo de NumPy). |
| `transmisor.py` | `Transmisor`: buffer FIFO de paquetes; crea la señal y la envía por su canal. |
| `canal.py` | `Canal`: atenúa la señal y le suma ruido térmico gaussiano, de forma vectorizada. |
| `enrutador.py` | `Enrutador`: tabla hash de rutas; descuenta el TTL y reenvía o descarta. |
| `receptor.py` | `Receptor`: acepta la señal según umbral de potencia, frecuencia de muestreo y MAC. |
| `cola.py` | `ColaFIFO`: TDA Cola sobre `collections.deque`. |
| `registro.py` | `RegistroPaquetes`: historial ordenado con búsqueda secuencial y binaria. |
| `espectro.py` | Espectro de magnitud con `numpy.fft.rfft`. |
| `visualizacion.py` | Gráficos PDF bajo estándar IEEE. |
| `modulacion.py` | Modulación BPSK y tasa de error de bits (BER). |
| `simulacion.py` | Construye el enlace, transmite el tráfico y exporta los resultados. |

## Estructura del repositorio

```
proyectotelecom/
├── main.py                  # punto de entrada; parámetros de la demostración
├── benchmark_busqueda.py    # comparación empírica de búsquedas (Hito 2)
├── requirements.txt
├── pyproject.toml, .flake8  # configuración de estilo PEP8
├── telecom/                 # código del simulador
├── tests/                   # pruebas automáticas (pytest)
├── resultados/              # gráficos generados (PDF)
└── docs/                    # informes de cada hito
```

## Instalación

Requiere Python 3.10 o superior.

```bash
git clone https://github.com/isidoragarcia/proyectotelecom.git
cd proyectotelecom
pip install -r requirements.txt
```

## Uso

```bash
python main.py               # ejecuta la simulación y exporta los gráficos
python -m pytest             # ejecuta las pruebas
python -m flake8             # revisa el estilo PEP8
python benchmark_busqueda.py # compara las búsquedas secuencial y binaria
```

Los parámetros de la simulación (`DISTANCIA_M`, `CANTIDAD_PAQUETES` y `SEMILLA`) están al inicio de `main.py`. Con la misma semilla se obtienen siempre los mismos resultados.

La simulación imprime los paquetes recibidos y los descartados por motivo, audita el registro con búsqueda binaria y exporta en `resultados/`:

- `espectro.pdf`: espectro de la señal recibida (FFT).
- `ber_bpsk.pdf`: tasa de error de bits de BPSK, simulada y teórica.

## Hitos

- [x] **Hito 1 – Arquitectura:** diagrama de clases y repositorio.
- [x] **Hito 2 – Algoritmia:** tabla hash de rutas, cola FIFO, búsqueda binaria y análisis de complejidad.
- [x] **Hito 3 – NumPy y gráficos IEEE:** señal vectorizada, FFT, gráficos IEEE, PEP8 y, como innovación, modulación BPSK.

## Autores

- Isidora García
- Alejandro Esté

Profesor de cátedra: Jonas Peñailillo P. · Profesor auxiliar: Lucas Marshall R.
