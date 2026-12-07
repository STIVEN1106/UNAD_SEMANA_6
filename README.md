# Fase 5 - Evaluación Final POA | Fundamentos de Programación (213022)

**Universidad Nacional Abierta y a Distancia (UNAD)**  
**Escuela:** Ciencias Básicas, Tecnología e Ingeniería (ECBTI)  
**Programa:** Ingeniería Electronica  
**Estudiante:** Stiven Javier Colón Alandete  
**Tutor:** Mauricio López  

---

## Descripción del Problema 1
Desarrollar una solución en Python bajo el paradigma de programación estructurada que permita evaluar el nivel de compromiso de clientes en una plataforma digital a partir de una matriz bidimensional con el formato `[ID del Cliente, Duración de la sesión en segundos, Número de clics]`.

### Reglas de Negocio
* **Alto:** Duración $> 180$ segundos **y** Clics $> 8$.
* **Bajo:** Duración $< 60$ segundos **o** Clics $< 3$.
* **Medio:** En cualquier otro caso.

---

## Estructura del Repositorio
* `problema1_compromiso.py`: Código fuente principal con la matriz de prueba, la función evaluadora `clasificar_compromiso()` y el procedimiento de salida `generar_informe()`.

## Ejecución
```bash
python problema1_compromiso.py
```
