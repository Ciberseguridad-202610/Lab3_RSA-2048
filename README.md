# Laboratorio 3 - Ciberseguridad

## Miembros del grupo

| Nombre             | Código    | Correo electrónico           |
|--------------------|-----------|------------------------------|
| Adrian Velasquez   | 202222737 | a.velasquezs@uniandes.edu.co |
| Andres Botero Ruiz | 202223503 | a.boteror@uniandes.edu.co    |
| Sergio Castaño     | 202310390 | sa.castanoa1@uniandes.edu.co |

## Descripción del laboratorio

En este repositorio se encuentra el código del algoritmo RSA-2048 para encriptar y desencriptar archivos.  
En general, se utilizó el paquete `cryptography` para implementar la solución.

### Algoritmo RSA-2048

El algoritmo RSA-2048 es uno de los algoritmos de clave asimétrica más seguros de hoy en día,
razón por la cual es frecuentemente utilziado para encriptar información, garantizando confidencialidad e integridad en los sistemas. Con el objetivo de proteger los archivos antes
de ser enviados por FTP, se diseñó un script en Python que permita cifrar y decifrar por medio de este algoritmo, 
utilizando una llave pública de 256 bytes (2048 bits) para encriptar y una llave privada de 256 bytes (2048 bits)
para desencriptar. Asimismo, se diseñó un generador de claves para simplificar el proceso de prueba y ejecución.

## Uso del código

Antes de empezar, es necesario tener acceso a la llave privada o pública, o ambas. Si no se tienen, 
se puede usar el generador de llaves para generar un par de llaves (privada y pública) en el siguiente repositorio:  
https://github.com/Ciberseguridad-202610/Key_Generator_V2

Una vez se tengan las llaves, para encriptar o desencriptar un archivo, se debe ejecutar el siguiente comando:

```zsh
python3 rsa.py <modo> <archivo> <llave>
```

Donde `<modo>` es el modo de operación a utilizar (e o d, para encriptar o desencriptar respectivamente), 
`<archivo>` es la ruta al archivo a encriptar/desencriptar y `<llave>` es la ruta a la llave pública o privada.

El resultado de la encriptación se guardará en un archivo con el mismo nombre que el archivo a encriptar pero con un prefijo `enc_`. 
Por ejemplo, si el archivo a encriptar es `archivo.txt`, el resultado se guardará en `enc_archivo.txt`. Al desencriptar, el resultado se guardará en un archivo con el mismo nombre que el archivo a desencriptar pero con un prefijo `dec_`. 
Por ejemplo, si el archivo a desencriptar es `enc_archivo.txt`, el resultado se guardará en `dec_enc_archivo.txt`.

## Ejemplo de uso

Asumiendo que se está corriendo desde `~/`, y que el archivo a encriptar se encuentra en `~/in.txt` y las llaves son  `k_private.pem` y `k_public.pem`, 
el comando para encriptar el archivo sería:


### Encriptar un archivo
```zsh
python3 rsa.py e ~/in.txt ~/k_public.key
```

### Desencriptar un archivo
```zsh
python3 rsa.py d ~/enc_in.txt ~/k_private.key
```

> **Nota**: Por completitud, es posible encriptar con la llave privada y desencriptar con la llave pública, 
> aunque esto no es recomendado para proteger la confidencialidad de los datos, 
> sino para garantizar la autenticidad de los mismos.  
> En este caso, el comando para encriptar sería:
> ```zsh
> python3 rsa.py e ~/in.txt ~/k_private.key
> ```
> Y el comando para desencriptar sería:
> ```zsh
> python3 rsa.py d ~/enc_in.txt ~/k_public.key
> ```