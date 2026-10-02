# Investigación de seguridad de redes

## 1. Objetivo

Investigar tecnologías y mecanismos de seguridad de redes que puedan contribuir al desarrollo de un sistema de Moving Target Defense (MTD) adaptativo, considerando la detección de amenazas, el control del tráfico y la modificación dinámica de la infraestructura de red.

## 2. Líneas de investigación

### 2.1. Redes definidas por software (SDN)

SDN permite separar el plano de control del plano de datos, facilitando la administración programable de la red. Se investigará su utilidad para modificar reglas de tráfico y aplicar respuestas dinámicas ante eventos de seguridad.

### 2.2. Monitoreo y detección

Se estudiarán herramientas y mecanismos para observar el tráfico, identificar comportamientos anómalos y generar información que pueda utilizarse para tomar decisiones de seguridad.

### 2.3. Moving Target Defense (MTD)

MTD busca reducir la exposición de los sistemas mediante cambios controlados en elementos de la infraestructura. Para el enfoque adaptativo, se investigará cómo relacionar los cambios de configuración con eventos detectados y criterios de decisión.

### 2.4. Honeypots y engaño

Los honeypots permiten representar servicios controlados para observar interacciones sospechosas. Se analizará su posible integración en un entorno experimental como mecanismo complementario de observación y engaño.

### 2.5. Automatización y respuesta

Se estudiará cómo automatizar acciones de red a partir de eventos y reglas definidas, considerando la validación de cada acción, el registro de resultados y la posibilidad de revertir cambios.

## 3. Entorno experimental propuesto

Como punto de partida, se propone investigar la combinación de Mininet, Open vSwitch (OVS), el controlador Ryu y el honeypot Conpot. Su compatibilidad, requisitos y utilidad deberán verificarse antes de confirmar la arquitectura.

## 4. Criterios de evaluación

* Capacidad de observación y control del tráfico.
* Compatibilidad con el entorno experimental.
* Posibilidad de automatizar cambios de red.
* Integración con mecanismos de detección.
* Registro de eventos y resultados.
* Requisitos de instalación y mantenimiento.
* Limitaciones y riesgos operativos.

## 5. Estado actual

Esta sección corresponde a una etapa de investigación. Las tecnologías mencionadas son candidatas y no deben considerarse instaladas, validadas ni seleccionadas hasta realizar las comprobaciones correspondientes.

## 6. Próximas actividades

1. Consultar la documentación oficial de cada tecnología.
2. Identificar requisitos y compatibilidades.
3. Definir una topología de laboratorio controlada.
4. Establecer pruebas de conectividad y control.
5. Documentar resultados antes de proponer mecanismos adaptativos.
