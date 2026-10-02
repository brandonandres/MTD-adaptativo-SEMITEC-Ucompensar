# Preparación e instalación del entorno experimental

## 1. Objetivo

Documentar los requisitos y procedimientos necesarios para preparar un entorno experimental de ciberseguridad orientado a la investigación de Moving Target Defense (MTD) adaptativo.

## 2. Estado de instalación

Este documento describe el procedimiento previsto. Los componentes se marcarán como instalados y verificados únicamente después de realizar las comprobaciones correspondientes.

## 3. Requisitos iniciales

Antes de comenzar, se debe definir y verificar:

* Sistema operativo y versión.
* Disponibilidad de permisos de administración.
* Recursos de CPU, memoria RAM y almacenamiento.
* Conectividad de red.
* Acceso a los repositorios oficiales de las herramientas.
* Mecanismo de respaldo de las configuraciones y los archivos del proyecto.

## 4. Tecnologías del entorno experimental inicial

### 4.1. Mininet

Se investigará su instalación y se comprobará que permite crear una topología de red virtual y establecer comunicación entre hosts simulados.

### 4.2. Open vSwitch (OVS)

Se verificará que el servicio esté disponible y que los switches virtuales puedan crearse y configurarse correctamente.

### 4.3. Ryu

Se documentará el procedimiento de instalación del controlador y se comprobará su ejecución y comunicación con el switch mediante OpenFlow.

Antes de instalarlo, se verificarán los requisitos de compatibilidad de su versión y sus dependencias.

### 4.4. Conpot

Se investigará su instalación y se comprobará que los servicios simulados funcionan dentro del entorno controlado.

La exposición de sus servicios se limitará a lo necesario para las pruebas autorizadas.

## 5. Procedimiento general

1. Identificar el sistema operativo y comprobar los requisitos.
2. Consultar la documentación oficial de cada tecnología.
3. Instalar los componentes compatibles con el entorno seleccionado.
4. Verificar cada componente de manera independiente.
5. Configurar la topología de red y las conexiones entre componentes.
6. Comprobar la comunicación entre el controlador y los switches.
7. Realizar pruebas controladas de conectividad y circulación del tráfico.
8. Documentar errores, ajustes y resultados.

## 6. Validación del entorno

La instalación se considerará verificada cuando existan evidencias de que:

* La topología virtual se crea correctamente.
* Los switches virtuales funcionan.
* El controlador puede comunicarse con los switches.
* El honeypot funciona y registra las interacciones de prueba.
* Las reglas configuradas producen el comportamiento de tráfico esperado.

La instalación de los componentes, por sí sola, no demuestra que el mecanismo de detección y redirección adaptativa esté funcionando.

## 7. Registro de resultados

Por cada instalación o prueba se registrarán la fecha, la versión, los comandos utilizados, los errores encontrados, las soluciones aplicadas y las evidencias obtenidas.

Las instrucciones definitivas se completarán una vez establecido el sistema operativo y validada la compatibilidad de las herramientas.
