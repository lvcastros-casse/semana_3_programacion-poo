# Semana 3: Programación Tradicional y Programación Orientada a Objetos

## Gestión de mascotas en Python

### Descripción
El presente proyecto tiene como objetivo comparar la Programación Tradicional y la Programación Orientada a Objetos (POO), mediante el desarrollo de dos programas en Python para registrar y mostrar información básica de mascotas.

### 1. Programación Tradicional
Se encuentra en la carpeta `programacion_tradicional`, en el archivo `tradicional.py`.

Este programa utiliza variables y funciones para solicitar mediante teclado los siguientes datos:
- Nombre de la mascota.
- Especie.
- Edad.

Posteriormente, muestra la información registrada de manera organizada.

### 2. Programación Orientada a Objetos (POO)
Se encuentra en la carpeta `programacion_poo` y está dividida en dos archivos:

- **mascota.py:** contiene la clase `Mascota`, sus atributos (nombre, especie y edad) y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- **main.py:** importa la clase `Mascota`, solicita los datos y crea dos objetos para mostrar su información y ejecutar sus métodos.

### Estructura del proyecto

```text
Semana_3/
│
├── programacion_tradicional/
│   └── tradicional.py
│
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
│
└── README.md
```

### Requisitos
- Python instalado en el equipo.
- Visual Studio Code o un editor compatible con Python.

### Ejecución

**Programa tradicional:**
```bash
python tradicional.py
```

**Programa orientado a objetos:**
```bash
python main.py
```

### Conclusión
Esta actividad permitió comprender las diferencias entre la Programación Tradicional y la Programación Orientada a Objetos. Ambos enfoques permiten resolver un mismo problema, pero organizan la información y las instrucciones de manera diferente. La POO facilita la organización del código mediante clases, atributos, objetos y métodos.
