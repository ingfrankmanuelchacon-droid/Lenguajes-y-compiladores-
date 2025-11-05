#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

// Diccionario de palabras reservadas
typedef struct {
    char ingles[20];
    char espanol[20];
} PalabraReservada;

PalabraReservada diccionario_magico[] = {
    {"auto", "auto"},
    {"break", "romper"},
    {"case", "caso"},
    {"char", "caracter"},
    {"const", "constante"},
    {"continue", "continuar"},
    {"default", "defecto"},
    {"do", "hacer"},
    {"double", "doble"},
    {"else", "sino"},
    {"enum", "enumeracion"},
    {"extern", "externo"},
    {"float", "flotante"},
    {"for", "para"},
    {"goto", "ir_a"},
    {"if", "si"},
    {"int", "entero"},
    {"long", "largo"},
    {"register", "registro"},
    {"return", "retornar"},
    {"short", "corto"},
    {"signed", "con_signo"},
    {"sizeof", "tamano_de"},
    {"static", "estatico"},
    {"struct", "estructura"},
    {"switch", "interruptor"},
    {"typedef", "definir_tipo"},
    {"union", "union"},
    {"unsigned", "sin_signo"},
    {"void", "vacio"},
    {"volatile", "volatil"},
    {"while", "mientras"}
};

int num_palabras = sizeof(diccionario_magico) / sizeof(diccionario_magico[0]);

// Función para buscar una palabra en el diccionario
char* buscar_en_diccionario(char* palabra) {
    for (int i = 0; i < num_palabras; i++) {
        if (strcmp(palabra, diccionario_magico[i].ingles) == 0) {
            return diccionario_magico[i].espanol;
        }
    }
    return NULL;
}

// Función principal que traduce el código
char* traducir_codigo(const char* codigo) {
    int estado = 0; // 0 = NORMAL, 1 = COMENTARIO_LINEA, 2 = STRING
    int i = 0;
    int longitud = strlen(codigo);
    
    // Buffer para el resultado (asumimos que el resultado no será más del doble del original)
    char* resultado = (char*)malloc(longitud * 2 + 1);
    int pos_resultado = 0;
    
    // Buffer temporal para palabras
    char palabra_temp[100];
    int pos_palabra = 0;
    
    while (i < longitud) {
        char letra = codigo[i];
        
        if (estado == 0) { // NORMAL
            // Verificar si empieza comentario de línea
            if (letra == '/' && i + 1 < longitud && codigo[i + 1] == '/') {
                resultado[pos_resultado++] = '/';
                resultado[pos_resultado++] = '/';
                i += 2;
                estado = 1; // COMENTARIO_LINEA
                continue;
            }
            // Verificar si empieza string
            else if (letra == '"') {
                resultado[pos_resultado++] = '"';
                i++;
                estado = 2; // STRING
                continue;
            }
            // Verificar si es una letra (inicio de palabra)
            else if (isalpha(letra) || letra == '_') {
                pos_palabra = 0;
                // Extraer la palabra completa
                while (i < longitud && (isalnum(codigo[i]) || codigo[i] == '_')) {
                    palabra_temp[pos_palabra++] = codigo[i++];
                }
                palabra_temp[pos_palabra] = '\0';
                
                // Buscar en el diccionario
                char* traduccion = buscar_en_diccionario(palabra_temp);
                if (traduccion != NULL) {
                    // Copiar la traducción
                    strcpy(&resultado[pos_resultado], traduccion);
                    pos_resultado += strlen(traduccion);
                } else {
                    // Copiar la palabra original
                    strcpy(&resultado[pos_resultado], palabra_temp);
                    pos_resultado += strlen(palabra_temp);
                }
                continue; // Ya avanzamos i en el while interno
            }
            else {
                // Copiar carácter normal
                resultado[pos_resultado++] = letra;
                i++;
            }
        }
        else if (estado == 1) { // COMENTARIO_LINEA
            resultado[pos_resultado++] = letra;
            if (letra == '\n') {
                estado = 0; // Volver a NORMAL
            }
            i++;
        }
        else if (estado == 2) { // STRING
            resultado[pos_resultado++] = letra;
            // Verificar si es el final del string (comilla no escapada)
            if (letra == '"' && (i == 0 || codigo[i - 1] != '\\')) {
                estado = 0; // Volver a NORMAL
            }
            i++;
        }
    }
    
    resultado[pos_resultado] = '\0';
    return resultado;
}

// Función para probar el traductor
int main() {
    // Código C de ejemplo
    const char* codigo_ejemplo = 
        "// This is a comment\n"
        "int main() {\n"
        "    if (x > 0) {\n"
        "        printf(\"Hello world\");\n"
        "    }\n"
        "    for (int i = 0; i < 10; i++) {\n"
        "        // do something\n"
        "    }\n"
        "    return 0;\n"
        "}";
    
    int numero;
    printf("=== CÓDIGO ORIGINAL ===\n%s\n", codigo_ejemplo);
    
    char* codigo_traducido = traducir_codigo(codigo_ejemplo);
    
    printf("\n=== CÓDIGO TRADUCIDO ===\n%s\n", codigo_traducido);
    
    // Liberar memoria
    free(codigo_traducido);
    
    printf("escribe un numero y presiona enter para salir:" );
    scanf("%d", &numero);
    
    return 0;
}