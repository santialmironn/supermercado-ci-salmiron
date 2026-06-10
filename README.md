# Sistema de procesamiento de compras - Supermercado

**Autor:** Santino Almiron Nanni
## Descripción

Este proyecto corresponde a un sistema desarrollado en Python para procesar compras de un supermercado.

El programa permite trabajar con registros de compras provenientes de un archivo CSV, ordenarlos por sucursal y producto, calcular importes, validar datos y obtener resultados generales del procesamiento.

El proyecto fue adaptado para incorporar pruebas unitarias automatizadas y un flujo de Integración Continua mediante GitHub Actions.

## Estructura del proyecto

```text
├── .github/ 
│ └── workflows/ 
│ └── ci.yml 
│ 
├── .gitignore 
├── COMPRAS_supermercado_desordenado_solo_sucursal.csv 
├── README.md 
├── procesamiento_compras.py 
├── requirements.txt 
└── test_procesamiento_compras.py
```

## Instalación

Para instalar las dependencias necesarias, ejecutar:

```bash
pip install -r requirements.txt
```

## Ejecución del sistema

Para ejecutar el programa principal:

```bash
python procesamiento_compras.py
```

Luego el programa solicitará ingresar el path del archivo CSV a procesar.

Ejemplo:

```text
COMPRAS_supermercado_desordenado_solo_sucursal.csv
```

## Ejecución de tests

Para ejecutar las pruebas unitarias:

```bash
pytest
```
Si las pruebas se ejecutan correctamente, la terminal mostrará un resultado indicando que todos los tests pasaron.

## Integración Continua

El proyecto utiliza GitHub Actions para ejecutar automáticamente los tests cuando se realiza un Pull Request hacia la rama principal.

El workflow se encuentra en:

```text
.github/workflows/ci.yml
```
