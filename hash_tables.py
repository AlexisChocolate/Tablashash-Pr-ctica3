"""
=============================================================================
  Práctica Avanzada: Implementación y Análisis de Tablas Hash
  con Datos Reales de Kaggle (Online Retail II UCI)
=============================================================================
  Curso     : Algoritmos y Estructuras de Datos (SIS210)
  Docente   : Mg. Aldo Hernán Zanabria Gálvez
  Universidad Nacional del Altiplano de Puno
  Semanas   : 5 y 6
=============================================================================
  Descripción:
    Este programa implementa tres estrategias de resolución de colisiones
    en tablas hash (encadenamiento separado, sondeo lineal y doble hashing),
    las compara con el diccionario nativo de Python, y genera gráficos
    de rendimiento usando datos reales del dataset Online Retail II UCI
    descargado de Kaggle.
=============================================================================
  Dataset   : Online Retail II UCI
  Fuente    : https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci
  Columnas  : Invoice, StockCode, Customer ID
=============================================================================
"""

import pandas as pd
import time
import matplotlib.pyplot as plt
import os


# =============================================================================
# CLASE 1: Tabla Hash con Encadenamiento Separado
# =============================================================================
class HashTableChaining:
    """
    Tabla hash que resuelve colisiones mediante encadenamiento separado.
    Cada posición de la tabla contiene una lista de pares (clave, valor).
    Cuando ocurre una colisión, el nuevo elemento se agrega a la lista
    correspondiente en esa posición.
    """

    def __init__(self, size):
        """
        Inicializa la tabla hash con el tamaño especificado.

        Parámetros:
            size (int): Número de posiciones (buckets) en la tabla.
        """
        self.size = size
        self.table = [[] for _ in range(size)]  # Lista de listas vacías
        self.collisions = 0  # Contador de colisiones

    def hash_function(self, key):
        """
        Función hash que transforma una clave en un índice.
        Utiliza la función hash() nativa de Python y aplica módulo.

        Parámetros:
            key: La clave a transformar.

        Retorna:
            int: Índice en la tabla (0 a size-1).
        """
        return hash(str(key)) % self.size

    def insert(self, key, value):
        """
        Inserta un par (clave, valor) en la tabla hash.
        Si la posición ya contiene elementos, se cuenta como colisión.

        Parámetros:
            key: Clave del elemento.
            value: Valor asociado a la clave.
        """
        index = self.hash_function(key)

        # Si la lista en esta posición ya tiene elementos, hay colisión
        if len(self.table[index]) > 0:
            self.collisions += 1

        # Se agrega el par al final de la lista en esa posición
        self.table[index].append((key, value))

    def search(self, key):
        """
        Busca un valor por su clave en la tabla hash.
        Recorre la lista en la posición correspondiente.

        Parámetros:
            key: La clave a buscar.

        Retorna:
            El valor asociado si se encuentra, None en caso contrario.
        """
        index = self.hash_function(key)

        # Recorrer la lista en la posición calculada
        for k, v in self.table[index]:
            if k == key:
                return v

        return None

    def load_factor(self, total_elements):
        """
        Calcula el factor de carga de la tabla: α = n / m.

        Parámetros:
            total_elements (int): Número de elementos insertados (n).

        Retorna:
            float: Factor de carga.
        """
        return total_elements / self.size


# =============================================================================
# CLASE 2: Tabla Hash con Sondeo Lineal (Direccionamiento Abierto)
# =============================================================================
class HashTableLinearProbing:
    """
    Tabla hash que resuelve colisiones mediante sondeo lineal.
    Si una posición está ocupada, busca secuencialmente la siguiente
    posición libre: h_i(k) = (h(k) + i) mod m.
    """

    def __init__(self, size):
        """
        Inicializa la tabla hash con el tamaño especificado.
        Cada posición comienza como None (vacía).

        Parámetros:
            size (int): Número de posiciones en la tabla.
        """
        self.size = size
        self.table = [None] * size  # Arreglo con posiciones vacías
        self.collisions = 0

    def hash_function(self, key):
        """Función hash: transforma clave en índice."""
        return hash(str(key)) % self.size

    def insert(self, key, value):
        """
        Inserta un par (clave, valor) usando sondeo lineal.
        Si la posición calculada está ocupada, avanza a la siguiente
        hasta encontrar una posición libre.

        Parámetros:
            key: Clave del elemento.
            value: Valor asociado.
        """
        index = self.hash_function(key)

        # Mientras la posición esté ocupada, sondear linealmente
        while self.table[index] is not None:
            self.collisions += 1
            index = (index + 1) % self.size  # Siguiente posición circular

        self.table[index] = (key, value)

    def search(self, key):
        """
        Busca un valor por su clave usando sondeo lineal.
        Recorre desde la posición hash hasta encontrar la clave
        o una posición vacía.

        Parámetros:
            key: La clave a buscar.

        Retorna:
            El valor asociado si se encuentra, None en caso contrario.
        """
        index = self.hash_function(key)
        start = index

        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + 1) % self.size

            # Si volvimos al inicio, la clave no existe
            if index == start:
                break

        return None

    def load_factor(self, total_elements):
        """Calcula el factor de carga: α = n / m."""
        return total_elements / self.size


# =============================================================================
# CLASE 3: Tabla Hash con Doble Hashing (Direccionamiento Abierto)
# =============================================================================
class HashTableDoubleHashing:
    """
    Tabla hash que resuelve colisiones mediante doble hashing.
    Utiliza una segunda función hash para determinar el tamaño del salto:
        h_i(k) = (h1(k) + i * h2(k)) mod m

    Este método reduce el agrupamiento primario y secundario,
    ofreciendo una distribución más uniforme que el sondeo lineal.
    """

    def __init__(self, size):
        """
        Inicializa la tabla hash para doble hashing.
        El tamaño debe ser preferiblemente un número primo para
        garantizar que h2(k) explore todas las posiciones.

        Parámetros:
            size (int): Número de posiciones en la tabla (primo recomendado).
        """
        self.size = size
        self.table = [None] * size
        self.collisions = 0

    def hash1(self, key):
        """Primera función hash: determina la posición inicial."""
        return hash(str(key)) % self.size

    def hash2(self, key):
        """
        Segunda función hash: determina el tamaño del salto.
        Se usa un primo menor que el tamaño de la tabla para
        garantizar que el salto nunca sea cero.
        Fórmula: h2(k) = primo - (hash(k) mod primo)
        """
        prime = self.size - 1  # Primo auxiliar menor que m
        return prime - (hash(str(key)) % prime)

    def insert(self, key, value):
        """
        Inserta un par (clave, valor) usando doble hashing.
        Si la posición h1(k) está ocupada, calcula el salto con h2(k)
        y avanza hasta encontrar una posición libre.

        Parámetros:
            key: Clave del elemento.
            value: Valor asociado.
        """
        index = self.hash1(key)
        step = self.hash2(key)

        # Mientras la posición esté ocupada, aplicar doble hashing
        while self.table[index] is not None:
            self.collisions += 1
            index = (index + step) % self.size  # Salto determinado por h2

        self.table[index] = (key, value)

    def search(self, key):
        """
        Busca un valor por su clave usando doble hashing.
        Aplica el mismo patrón de saltos que en la inserción.

        Parámetros:
            key: La clave a buscar.

        Retorna:
            El valor asociado si se encuentra, None en caso contrario.
        """
        index = self.hash1(key)
        step = self.hash2(key)
        start = index
        first = True

        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + step) % self.size

            if index == start and not first:
                break
            first = False

        return None

    def load_factor(self, total_elements):
        """Calcula el factor de carga: α = n / m."""
        return total_elements / self.size


# =============================================================================
# FUNCIÓN PRINCIPAL: Carga de datos, experimentación y generación de gráficos
# =============================================================================
def main():
    """
    Función principal que ejecuta todo el experimento:
    1. Carga y limpia el dataset de Kaggle.
    2. Inserta claves en las 3 tablas hash + diccionario nativo.
    3. Mide tiempos de inserción y búsqueda.
    4. Cuenta colisiones y calcula factores de carga.
    5. Genera tabla comparativa y gráficos de rendimiento.
    """

    # Crear directorio para guardar gráficos
    script_dir = os.path.dirname(os.path.abspath(__file__))
    results_dir = os.path.join(script_dir, "..", "results")
    os.makedirs(results_dir, exist_ok=True)

    # =========================================================================
    # 1. CARGA Y LIMPIEZA DEL DATASET
    # =========================================================================
    print("=" * 65)
    print("  PRÁCTICA AVANZADA: TABLAS HASH CON DATOS REALES DE KAGGLE")
    print("  Dataset: Online Retail II UCI")
    print("=" * 65)

    # Cargar dataset (ajustar ruta según ubicación del archivo)
    data_path = os.path.join(script_dir, "..", "data", "online_retail_sample.csv")
    df = pd.read_csv(data_path)

    # Limpieza básica: eliminar filas con valores nulos
    df = df.dropna()

    print(f"\nRegistros cargados después de limpieza: {len(df)}")
    print(f"Columnas del dataset: {list(df.columns)}")

    # =========================================================================
    # 2. SELECCIÓN DE CLAVES
    # =========================================================================
    # Usar Invoice como clave (código único de factura)
    # Se pueden probar también StockCode o Customer ID
    keys = df["Invoice"].astype(str).head(10000).tolist()
    print(f"Claves seleccionadas (Invoice): {len(keys)}")
    print(f"Claves únicas: {len(set(keys))}")

    # Tamaño de la tabla: número primo mayor al total de claves
    # Esto mejora la distribución de la función hash
    table_size = 20011

    print(f"Tamaño de la tabla hash: {table_size}")

    # =========================================================================
    # 3. PRUEBA CON ENCADENAMIENTO SEPARADO
    # =========================================================================
    print("\n" + "-" * 65)
    print("  MÉTODO 1: Encadenamiento Separado")
    print("-" * 65)

    hash_chain = HashTableChaining(table_size)

    # Medir tiempo de inserción
    start_time = time.time()
    for key in keys:
        hash_chain.insert(key, {"Invoice": key})
    insert_time_chain = time.time() - start_time

    # Medir tiempo de búsqueda (primeras 1000 claves)
    start_time = time.time()
    for key in keys[:1000]:
        hash_chain.search(key)
    search_time_chain = time.time() - start_time

    print(f"  Tiempo de inserción : {insert_time_chain:.6f} s")
    print(f"  Tiempo de búsqueda  : {search_time_chain:.6f} s")
    print(f"  Colisiones          : {hash_chain.collisions}")
    print(f"  Factor de carga     : {hash_chain.load_factor(len(keys)):.4f}")

    # =========================================================================
    # 4. PRUEBA CON SONDEO LINEAL
    # =========================================================================
    print("\n" + "-" * 65)
    print("  MÉTODO 2: Sondeo Lineal")
    print("-" * 65)

    hash_linear = HashTableLinearProbing(table_size)

    start_time = time.time()
    for key in keys:
        hash_linear.insert(key, {"Invoice": key})
    insert_time_linear = time.time() - start_time

    start_time = time.time()
    for key in keys[:1000]:
        hash_linear.search(key)
    search_time_linear = time.time() - start_time

    print(f"  Tiempo de inserción : {insert_time_linear:.6f} s")
    print(f"  Tiempo de búsqueda  : {search_time_linear:.6f} s")
    print(f"  Colisiones          : {hash_linear.collisions}")
    print(f"  Factor de carga     : {hash_linear.load_factor(len(keys)):.4f}")

    # =========================================================================
    # 5. PRUEBA CON DOBLE HASHING
    # =========================================================================
    print("\n" + "-" * 65)
    print("  MÉTODO 3: Doble Hashing")
    print("-" * 65)

    hash_double = HashTableDoubleHashing(table_size)

    start_time = time.time()
    for key in keys:
        hash_double.insert(key, {"Invoice": key})
    insert_time_double = time.time() - start_time

    start_time = time.time()
    for key in keys[:1000]:
        hash_double.search(key)
    search_time_double = time.time() - start_time

    print(f"  Tiempo de inserción : {insert_time_double:.6f} s")
    print(f"  Tiempo de búsqueda  : {search_time_double:.6f} s")
    print(f"  Colisiones          : {hash_double.collisions}")
    print(f"  Factor de carga     : {hash_double.load_factor(len(keys)):.4f}")

    # =========================================================================
    # 6. COMPARACIÓN CON DICCIONARIO NATIVO DE PYTHON
    # =========================================================================
    print("\n" + "-" * 65)
    print("  MÉTODO 4: Diccionario Nativo de Python (referencia)")
    print("-" * 65)

    native_dict = {}

    start_time = time.time()
    for key in keys:
        native_dict[key] = {"Invoice": key}
    insert_time_dict = time.time() - start_time

    start_time = time.time()
    for key in keys[:1000]:
        native_dict.get(key)
    search_time_dict = time.time() - start_time

    print(f"  Tiempo de inserción : {insert_time_dict:.6f} s")
    print(f"  Tiempo de búsqueda  : {search_time_dict:.6f} s")
    print(f"  Colisiones          : N/A (implementación interna)")
    print(f"  Factor de carga     : N/A (redimensionamiento dinámico)")

    # =========================================================================
    # 7. TABLA COMPARATIVA DE RESULTADOS
    # =========================================================================
    print("\n" + "=" * 65)
    print("  TABLA COMPARATIVA DE RESULTADOS")
    print("=" * 65)

    results = pd.DataFrame({
        "Método": [
            "Encadenamiento",
            "Sondeo Lineal",
            "Doble Hashing",
            "Dict. Nativo Python"
        ],
        "T. Inserción (s)": [
            insert_time_chain,
            insert_time_linear,
            insert_time_double,
            insert_time_dict
        ],
        "T. Búsqueda (s)": [
            search_time_chain,
            search_time_linear,
            search_time_double,
            search_time_dict
        ],
        "Colisiones": [
            hash_chain.collisions,
            hash_linear.collisions,
            hash_double.collisions,
            0
        ],
        "Factor de Carga": [
            hash_chain.load_factor(len(keys)),
            hash_linear.load_factor(len(keys)),
            hash_double.load_factor(len(keys)),
            len(keys) / table_size
        ]
    })

    print(results.to_string(index=False))

    # =========================================================================
    # 8. GENERACIÓN DE GRÁFICOS
    # =========================================================================

    # Colores personalizados para los gráficos
    colors = ["#4682B4", "#5F9EA0", "#2E8B57", "#DAA520"]

    # --- Gráfico 1: Tiempo de Inserción ---
    plt.figure(figsize=(10, 6))
    bars = plt.bar(results["Método"], results["T. Inserción (s)"], color=colors, edgecolor="black")
    plt.title("Comparación de Tiempo de Inserción", fontsize=14, fontweight="bold")
    plt.xlabel("Método", fontsize=12)
    plt.ylabel("Tiempo (segundos)", fontsize=12)
    plt.xticks(rotation=15, ha="right")
    # Agregar etiquetas de valor sobre cada barra
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f"{height:.6f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "01_tiempo_insercion.png"), dpi=150)
    plt.close()
    print("\n[✓] Gráfico guardado: 01_tiempo_insercion.png")

    # --- Gráfico 2: Tiempo de Búsqueda ---
    plt.figure(figsize=(10, 6))
    bars = plt.bar(results["Método"], results["T. Búsqueda (s)"], color=colors, edgecolor="black")
    plt.title("Comparación de Tiempo de Búsqueda", fontsize=14, fontweight="bold")
    plt.xlabel("Método", fontsize=12)
    plt.ylabel("Tiempo (segundos)", fontsize=12)
    plt.xticks(rotation=15, ha="right")
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f"{height:.6f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "02_tiempo_busqueda.png"), dpi=150)
    plt.close()
    print("[✓] Gráfico guardado: 02_tiempo_busqueda.png")

    # --- Gráfico 3: Número de Colisiones ---
    collision_methods = results["Método"][:3]  # Solo las 3 tablas hash manuales
    collision_values = results["Colisiones"][:3]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(collision_methods, collision_values, color=colors[:3], edgecolor="black")
    plt.title("Comparación de Colisiones por Método", fontsize=14, fontweight="bold")
    plt.xlabel("Método", fontsize=12)
    plt.ylabel("Número de Colisiones", fontsize=12)
    plt.xticks(rotation=15, ha="right")
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f"{int(height)}", ha="center", va="bottom", fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "03_colisiones.png"), dpi=150)
    plt.close()
    print("[✓] Gráfico guardado: 03_colisiones.png")

    # --- Gráfico 4: Factor de Carga ---
    plt.figure(figsize=(10, 6))
    bars = plt.bar(results["Método"], results["Factor de Carga"], color=colors, edgecolor="black")
    plt.title("Factor de Carga por Método", fontsize=14, fontweight="bold")
    plt.xlabel("Método", fontsize=12)
    plt.ylabel("Factor de Carga (α = n/m)", fontsize=12)
    plt.xticks(rotation=15, ha="right")
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f"{height:.4f}", ha="center", va="bottom", fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "04_factor_carga.png"), dpi=150)
    plt.close()
    print("[✓] Gráfico guardado: 04_factor_carga.png")

    # --- Gráfico 5: Comparación General (subplots) ---
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Análisis Completo de Tablas Hash - Online Retail II UCI",
                 fontsize=16, fontweight="bold")

    # Subplot 1: Inserción
    axes[0, 0].bar(results["Método"], results["T. Inserción (s)"], color=colors, edgecolor="black")
    axes[0, 0].set_title("Tiempo de Inserción")
    axes[0, 0].set_ylabel("Segundos")
    axes[0, 0].tick_params(axis="x", rotation=20)

    # Subplot 2: Búsqueda
    axes[0, 1].bar(results["Método"], results["T. Búsqueda (s)"], color=colors, edgecolor="black")
    axes[0, 1].set_title("Tiempo de Búsqueda")
    axes[0, 1].set_ylabel("Segundos")
    axes[0, 1].tick_params(axis="x", rotation=20)

    # Subplot 3: Colisiones
    axes[1, 0].bar(collision_methods, collision_values, color=colors[:3], edgecolor="black")
    axes[1, 0].set_title("Colisiones")
    axes[1, 0].set_ylabel("Cantidad")
    axes[1, 0].tick_params(axis="x", rotation=20)

    # Subplot 4: Factor de Carga
    axes[1, 1].bar(results["Método"], results["Factor de Carga"], color=colors, edgecolor="black")
    axes[1, 1].set_title("Factor de Carga")
    axes[1, 1].set_ylabel("α = n/m")
    axes[1, 1].tick_params(axis="x", rotation=20)

    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "05_analisis_completo.png"), dpi=150)
    plt.close()
    print("[✓] Gráfico guardado: 05_analisis_completo.png")

    print("\n" + "=" * 65)
    print("  EXPERIMENTO FINALIZADO EXITOSAMENTE")
    print("  Gráficos guardados en la carpeta 'results/'")
    print("=" * 65)


# =============================================================================
# Punto de entrada del programa
# =============================================================================
if __name__ == "__main__":
    main()
