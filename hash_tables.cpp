/*
 * =============================================================================
 *   Práctica Avanzada: Implementación y Análisis de Tablas Hash
 *   con Datos Reales de Kaggle (Online Retail II UCI)
 * =============================================================================
 *   Curso     : Algoritmos y Estructuras de Datos (SIS210)
 *   Docente   : Mg. Aldo Hernán Zanabria Gálvez
 *   Universidad Nacional del Altiplano de Puno
 *   Semanas   : 5 y 6
 * =============================================================================
 *   Descripción:
 *     Implementación en C++ de tres estrategias de resolución de colisiones
 *     en tablas hash: encadenamiento separado, sondeo lineal y doble hashing.
 *     Se utilizan datos reales del dataset Online Retail II UCI de Kaggle
 *     para medir tiempos de inserción, búsqueda, colisiones y factor de carga.
 * =============================================================================
 *   Dataset   : Online Retail II UCI
 *   Fuente    : https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci
 *   Columnas  : Invoice, StockCode, Customer ID
 * =============================================================================
 *   Compilación: g++ -o hash_tables hash_tables.cpp -std=c++17
 *   Ejecución  : ./hash_tables
 * =============================================================================
 */

#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <list>
#include <chrono>
#include <string>
#include <iomanip>

using namespace std;


// =============================================================================
// Estructura para almacenar un registro (par clave-valor)
// =============================================================================
struct Record {
    string key;     // Clave del registro (ej: número de factura)
    string value;   // Valor asociado
};


// =============================================================================
// CLASE 1: Tabla Hash con Encadenamiento Separado
// =============================================================================
/**
 * Resuelve colisiones mediante listas enlazadas en cada posición.
 * Cuando dos claves generan el mismo índice, ambas se almacenan
 * en la lista correspondiente a esa posición.
 *
 * Ventaja: No tiene límite de capacidad (las listas crecen dinámicamente).
 * Desventaja: Uso adicional de memoria por los punteros de la lista.
 */
class HashTableChaining {
private:
    int size;                       // Tamaño de la tabla (m)
    vector<list<Record>> table;     // Vector de listas enlazadas
    int collisions;                 // Contador de colisiones

public:
    /**
     * Constructor: inicializa la tabla con el tamaño especificado.
     * @param tableSize Número de posiciones (buckets) en la tabla.
     */
    HashTableChaining(int tableSize) {
        size = tableSize;
        table.resize(size);
        collisions = 0;
    }

    /**
     * Función hash: transforma una clave string en un índice entero.
     * Utiliza el algoritmo de hash polinomial con base 31:
     *   hash = sum(c_i * 31^i) mod m
     *
     * @param key La clave a transformar.
     * @return Índice en la tabla (0 a size-1).
     */
    int hashFunction(string key) {
        unsigned long hashVal = 0;

        for (char c : key) {
            hashVal = hashVal * 31 + c;
        }

        return hashVal % size;
    }

    /**
     * Inserta un par (clave, valor) en la tabla.
     * Si la posición ya contiene elementos, se registra una colisión.
     *
     * @param key Clave del registro.
     * @param value Valor asociado.
     */
    void insert(string key, string value) {
        int index = hashFunction(key);

        // Si la lista en esta posición no está vacía, hay colisión
        if (!table[index].empty()) {
            collisions++;
        }

        // Agregar el registro a la lista
        table[index].push_back({key, value});
    }

    /**
     * Busca un valor por su clave.
     * Recorre la lista enlazada en la posición hash.
     *
     * @param key La clave a buscar.
     * @return El valor si se encuentra, "No encontrado" en caso contrario.
     */
    string search(string key) {
        int index = hashFunction(key);

        for (Record r : table[index]) {
            if (r.key == key) {
                return r.value;
            }
        }

        return "No encontrado";
    }

    /** @return Número total de colisiones registradas. */
    int getCollisions() {
        return collisions;
    }

    /**
     * Calcula el factor de carga: α = n / m.
     * @param totalElements Número de elementos insertados (n).
     * @return Factor de carga como valor decimal.
     */
    double loadFactor(int totalElements) {
        return static_cast<double>(totalElements) / size;
    }
};


// =============================================================================
// CLASE 2: Tabla Hash con Sondeo Lineal (Direccionamiento Abierto)
// =============================================================================
/**
 * Resuelve colisiones buscando la siguiente posición libre de forma secuencial.
 * Fórmula: h_i(k) = (h(k) + i) mod m, donde i = 0, 1, 2, ...
 *
 * Ventaja: No usa memoria adicional (todo se almacena en el arreglo).
 * Desventaja: Puede generar agrupamientos primarios (clusters).
 */
class HashTableLinear {
private:
    int size;                   // Tamaño de la tabla
    vector<Record> table;       // Arreglo de registros
    vector<bool> occupied;      // Indica si cada posición está ocupada
    int collisions;

public:
    /**
     * Constructor: inicializa la tabla con todas las posiciones vacías.
     * @param tableSize Número de posiciones en la tabla.
     */
    HashTableLinear(int tableSize) {
        size = tableSize;
        table.resize(size);
        occupied.resize(size, false);   // Todas las posiciones libres
        collisions = 0;
    }

    /** Función hash polinomial con base 31. */
    int hashFunction(string key) {
        unsigned long hashVal = 0;

        for (char c : key) {
            hashVal = hashVal * 31 + c;
        }

        return hashVal % size;
    }

    /**
     * Inserta usando sondeo lineal.
     * Si la posición está ocupada, avanza secuencialmente.
     */
    void insert(string key, string value) {
        int index = hashFunction(key);

        // Sondeo lineal: avanzar mientras la posición esté ocupada
        while (occupied[index]) {
            collisions++;
            index = (index + 1) % size;     // Siguiente posición (circular)
        }

        table[index] = {key, value};
        occupied[index] = true;
    }

    /**
     * Busca usando sondeo lineal.
     * Sigue el mismo patrón de avance que la inserción.
     */
    string search(string key) {
        int index = hashFunction(key);
        int start = index;

        while (occupied[index]) {
            if (table[index].key == key) {
                return table[index].value;
            }

            index = (index + 1) % size;

            // Si volvemos al inicio, la clave no existe
            if (index == start) {
                break;
            }
        }

        return "No encontrado";
    }

    int getCollisions() {
        return collisions;
    }

    double loadFactor(int totalElements) {
        return static_cast<double>(totalElements) / size;
    }
};


// =============================================================================
// CLASE 3: Tabla Hash con Doble Hashing (Direccionamiento Abierto)
// =============================================================================
/**
 * Resuelve colisiones usando una segunda función hash para determinar
 * el tamaño del salto:
 *   h_i(k) = (h1(k) + i * h2(k)) mod m
 *
 * h1(k): posición inicial.
 * h2(k): tamaño del salto (nunca debe ser 0).
 *
 * Ventaja: Elimina el agrupamiento primario y secundario.
 * Desventaja: Requiere que m sea primo para explorar todas las posiciones.
 */
class HashTableDoubleHash {
private:
    int size;
    vector<Record> table;
    vector<bool> occupied;
    int collisions;

public:
    HashTableDoubleHash(int tableSize) {
        size = tableSize;
        table.resize(size);
        occupied.resize(size, false);
        collisions = 0;
    }

    /**
     * Primera función hash: determina la posición inicial.
     * Usa hash polinomial con base 31.
     */
    int hash1(string key) {
        unsigned long hashVal = 0;

        for (char c : key) {
            hashVal = hashVal * 31 + c;
        }

        return hashVal % size;
    }

    /**
     * Segunda función hash: determina el tamaño del salto.
     * Fórmula: h2(k) = primo - (hash(k) mod primo)
     * Se usa un primo menor que m para evitar saltos de tamaño 0.
     */
    int hash2(string key) {
        unsigned long hashVal = 0;
        int prime = size - 2;   // Primo auxiliar menor que m

        for (char c : key) {
            hashVal = hashVal * 37 + c;     // Base diferente (37) para independencia
        }

        return prime - (hashVal % prime);
    }

    /**
     * Inserta usando doble hashing.
     * Si h1(k) está ocupado, salta de h2(k) en h2(k) posiciones.
     */
    void insert(string key, string value) {
        int index = hash1(key);
        int step = hash2(key);      // Tamaño del salto

        // Doble hashing: saltar con paso variable
        while (occupied[index]) {
            collisions++;
            index = (index + step) % size;
        }

        table[index] = {key, value};
        occupied[index] = true;
    }

    /**
     * Busca usando doble hashing.
     * Aplica el mismo patrón de saltos que en la inserción.
     */
    string search(string key) {
        int index = hash1(key);
        int step = hash2(key);
        int start = index;
        bool first = true;

        while (occupied[index]) {
            if (table[index].key == key) {
                return table[index].value;
            }

            index = (index + step) % size;

            if (index == start && !first) {
                break;
            }
            first = false;
        }

        return "No encontrado";
    }

    int getCollisions() {
        return collisions;
    }

    double loadFactor(int totalElements) {
        return static_cast<double>(totalElements) / size;
    }
};


// =============================================================================
// FUNCIÓN: Leer claves desde un archivo CSV
// =============================================================================
/**
 * Lee la primera columna (Invoice) de un archivo CSV.
 * Ignora la cabecera y limita la lectura a un número máximo de registros.
 *
 * @param filename Ruta al archivo CSV.
 * @param limit Número máximo de claves a leer.
 * @return Vector con las claves leídas.
 */
vector<string> readKeysFromCSV(string filename, int limit) {
    vector<string> keys;
    ifstream file(filename);
    string line;

    // Verificar que el archivo se abrió correctamente
    if (!file.is_open()) {
        cerr << "Error: No se pudo abrir el archivo " << filename << endl;
        return keys;
    }

    // Saltar la cabecera
    getline(file, line);

    // Leer cada línea y extraer la primera columna (Invoice)
    while (getline(file, line) && keys.size() < static_cast<size_t>(limit)) {
        stringstream ss(line);
        string column;
        vector<string> columns;

        while (getline(ss, column, ',')) {
            columns.push_back(column);
        }

        if (!columns.empty()) {
            keys.push_back(columns[0]);     // Primera columna = Invoice
        }
    }

    file.close();
    return keys;
}


// =============================================================================
// FUNCIÓN PRINCIPAL
// =============================================================================
int main() {
    // Configuración del experimento
    string filename = "../data/online_retail_sample.csv";
    int limit = 10000;          // Número de registros a procesar
    int tableSize = 20011;      // Tamaño de la tabla (número primo)

    cout << "=================================================================" << endl;
    cout << "  PRÁCTICA AVANZADA: TABLAS HASH CON DATOS REALES DE KAGGLE" << endl;
    cout << "  Dataset: Online Retail II UCI" << endl;
    cout << "  Implementación en C++" << endl;
    cout << "=================================================================" << endl;

    // =========================================================================
    // 1. Leer claves del CSV
    // =========================================================================
    vector<string> keys = readKeysFromCSV(filename, limit);

    if (keys.empty()) {
        cerr << "Error: No se pudieron leer claves del archivo." << endl;
        return 1;
    }

    cout << "\nClaves cargadas: " << keys.size() << endl;
    cout << "Tamaño de tabla: " << tableSize << endl;

    // Crear instancias de las tres tablas hash
    HashTableChaining hashChain(tableSize);
    HashTableLinear hashLinear(tableSize);
    HashTableDoubleHash hashDouble(tableSize);

    // =========================================================================
    // 2. Experimento con Encadenamiento Separado
    // =========================================================================
    cout << "\n-----------------------------------------------------------------" << endl;
    cout << "  MÉTODO 1: Encadenamiento Separado" << endl;
    cout << "-----------------------------------------------------------------" << endl;

    // Medir tiempo de inserción
    auto start = chrono::high_resolution_clock::now();
    for (const string& key : keys) {
        hashChain.insert(key, key);
    }
    auto end = chrono::high_resolution_clock::now();
    chrono::duration<double> insertChainTime = end - start;

    // Medir tiempo de búsqueda (primeras 1000 claves)
    start = chrono::high_resolution_clock::now();
    for (int i = 0; i < 1000 && i < static_cast<int>(keys.size()); i++) {
        hashChain.search(keys[i]);
    }
    end = chrono::high_resolution_clock::now();
    chrono::duration<double> searchChainTime = end - start;

    cout << fixed << setprecision(6);
    cout << "  Tiempo de inserción : " << insertChainTime.count() << " s" << endl;
    cout << "  Tiempo de búsqueda  : " << searchChainTime.count() << " s" << endl;
    cout << "  Colisiones          : " << hashChain.getCollisions() << endl;
    cout << "  Factor de carga     : " << fixed << setprecision(4)
         << hashChain.loadFactor(keys.size()) << endl;

    // =========================================================================
    // 3. Experimento con Sondeo Lineal
    // =========================================================================
    cout << "\n-----------------------------------------------------------------" << endl;
    cout << "  MÉTODO 2: Sondeo Lineal" << endl;
    cout << "-----------------------------------------------------------------" << endl;

    start = chrono::high_resolution_clock::now();
    for (const string& key : keys) {
        hashLinear.insert(key, key);
    }
    end = chrono::high_resolution_clock::now();
    chrono::duration<double> insertLinearTime = end - start;

    start = chrono::high_resolution_clock::now();
    for (int i = 0; i < 1000 && i < static_cast<int>(keys.size()); i++) {
        hashLinear.search(keys[i]);
    }
    end = chrono::high_resolution_clock::now();
    chrono::duration<double> searchLinearTime = end - start;

    cout << fixed << setprecision(6);
    cout << "  Tiempo de inserción : " << insertLinearTime.count() << " s" << endl;
    cout << "  Tiempo de búsqueda  : " << searchLinearTime.count() << " s" << endl;
    cout << "  Colisiones          : " << hashLinear.getCollisions() << endl;
    cout << "  Factor de carga     : " << fixed << setprecision(4)
         << hashLinear.loadFactor(keys.size()) << endl;

    // =========================================================================
    // 4. Experimento con Doble Hashing
    // =========================================================================
    cout << "\n-----------------------------------------------------------------" << endl;
    cout << "  MÉTODO 3: Doble Hashing" << endl;
    cout << "-----------------------------------------------------------------" << endl;

    start = chrono::high_resolution_clock::now();
    for (const string& key : keys) {
        hashDouble.insert(key, key);
    }
    end = chrono::high_resolution_clock::now();
    chrono::duration<double> insertDoubleTime = end - start;

    start = chrono::high_resolution_clock::now();
    for (int i = 0; i < 1000 && i < static_cast<int>(keys.size()); i++) {
        hashDouble.search(keys[i]);
    }
    end = chrono::high_resolution_clock::now();
    chrono::duration<double> searchDoubleTime = end - start;

    cout << fixed << setprecision(6);
    cout << "  Tiempo de inserción : " << insertDoubleTime.count() << " s" << endl;
    cout << "  Tiempo de búsqueda  : " << searchDoubleTime.count() << " s" << endl;
    cout << "  Colisiones          : " << hashDouble.getCollisions() << endl;
    cout << "  Factor de carga     : " << fixed << setprecision(4)
         << hashDouble.loadFactor(keys.size()) << endl;

    // =========================================================================
    // 5. Tabla Comparativa Final
    // =========================================================================
    cout << "\n=================================================================" << endl;
    cout << "  TABLA COMPARATIVA DE RESULTADOS (C++)" << endl;
    cout << "=================================================================" << endl;

    cout << left << setw(22) << "Método"
         << right << setw(15) << "T.Inserción(s)"
         << setw(15) << "T.Búsqueda(s)"
         << setw(12) << "Colisiones"
         << setw(14) << "Factor Carga" << endl;

    cout << string(78, '-') << endl;

    cout << fixed;
    cout << left << setw(22) << "Encadenamiento"
         << right << setprecision(6) << setw(15) << insertChainTime.count()
         << setw(15) << searchChainTime.count()
         << setw(12) << hashChain.getCollisions()
         << setprecision(4) << setw(14) << hashChain.loadFactor(keys.size()) << endl;

    cout << left << setw(22) << "Sondeo Lineal"
         << right << setprecision(6) << setw(15) << insertLinearTime.count()
         << setw(15) << searchLinearTime.count()
         << setw(12) << hashLinear.getCollisions()
         << setprecision(4) << setw(14) << hashLinear.loadFactor(keys.size()) << endl;

    cout << left << setw(22) << "Doble Hashing"
         << right << setprecision(6) << setw(15) << insertDoubleTime.count()
         << setw(15) << searchDoubleTime.count()
         << setw(12) << hashDouble.getCollisions()
         << setprecision(4) << setw(14) << hashDouble.loadFactor(keys.size()) << endl;

    cout << "\n=================================================================" << endl;
    cout << "  EXPERIMENTO FINALIZADO EXITOSAMENTE" << endl;
    cout << "=================================================================" << endl;

    return 0;
}
