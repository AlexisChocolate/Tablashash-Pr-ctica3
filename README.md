# Práctica Avanzada: Tablas Hash con Datos Reales de Kaggle

## Información General

| Campo | Detalle |
|-------|---------|
| **Curso** | Algoritmos y Estructuras de Datos (SIS210) |
| **Docente** | Mg. Aldo Hernán Zanabria Gálvez |
| **Universidad** | Universidad Nacional del Altiplano de Puno |
| **Semanas** | 5 y 6 |
| **Lenguajes** | Python y C++ |

## Descripción

Implementación y análisis comparativo de tres estrategias de resolución de colisiones en tablas hash utilizando datos reales del dataset **Online Retail II UCI** de Kaggle:

1. **Encadenamiento Separado** — cada posición contiene una lista enlazada de elementos.
2. **Sondeo Lineal** — busca secuencialmente la siguiente posición libre.
3. **Doble Hashing** — utiliza una segunda función hash para determinar el salto.

Se compara además con el **diccionario nativo de Python** como referencia de rendimiento.

## Dataset

- **Nombre:** Online Retail II UCI
- **Fuente:** [Kaggle - Online Retail II UCI](https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci)
- **Descripción:** Transacciones de una tienda online registrada en Reino Unido (2009-2011)
- **Columnas utilizadas:** `Invoice`, `StockCode`, `Customer ID`
- **Registros procesados:** 10,000

## Estructura del Repositorio

```
hash-tables-lab/
├── README.md
├── python/
│   └── hash_tables.py          # Implementación en Python
├── cpp/
│   └── hash_tables.cpp         # Implementación en C++
├── data/
│   └── online_retail_sample.csv # Muestra de 10,000 registros
└── results/
    ├── 01_tiempo_insercion.png
    ├── 02_tiempo_busqueda.png
    ├── 03_colisiones.png
    ├── 04_factor_carga.png
    └── 05_analisis_completo.png
```

## Ejecución

### Python

```bash
cd python
pip install pandas matplotlib
python hash_tables.py
```

### C++

```bash
cd cpp
g++ -o hash_tables hash_tables.cpp -std=c++17
./hash_tables
```

## Métricas Evaluadas

- Tiempo de inserción de 10,000 registros
- Tiempo de búsqueda de 1,000 registros
- Número de colisiones
- Factor de carga (α = n/m)

## Resultados

Los gráficos comparativos se generan automáticamente en la carpeta `results/` al ejecutar el código Python.

## Tecnologías

- Python 3.x (pandas, matplotlib)
- C++17 (STL: vector, list, chrono)
- Dataset real de Kaggle
