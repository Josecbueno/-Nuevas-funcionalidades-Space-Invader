Video:https://drive.google.com/file/d/1t532elzMxMQxE2QLQ7hpuWRnDLcn-EMV/view?usp=sharing
Reto 1. Fondo del juego

Para este reto teníamos que incorporar una imagen de fondo al videojuego.

¿Qué hemos cambiado?

En main.py hemos cargado la imagen de fondo utilizando la función load_image().

Hemos utilizado pygame.transform.scale() para adaptar la imagen al tamaño de la ventana.

Hemos utilizado screen.blit() para dibujar el fondo en la pantalla.

Resultado: ahora el juego cuenta con una imagen de fondo en lugar de mostrar únicamente un color.

Reto 2. Disparos del jugador y destrucción de meteoritos

Para este reto teníamos que permitir que el jugador disparase y pudiese destruir meteoritos para conseguir puntos.

¿Qué hemos cambiado?

Hemos creado el archivo bullet.py, donde hemos implementado la clase Bullet.

Hemos añadido la posibilidad de disparar pulsando la barra espaciadora desde main.py.

Hemos programado el movimiento de los proyectiles hacia arriba.

Hemos añadido comprobaciones para detectar cuándo un proyectil colisiona con un meteorito.

Cuando se produce una colisión, eliminamos el proyectil y el meteorito original.

Hemos añadido una recompensa de 5 puntos por destruir un meteorito.

También hemos añadido la reproducción del sonido de explosión.

Resultado: el jugador puede disparar, destruir meteoritos y conseguir puntos adicionales.

Reto 3. Efectos de sonido

Para este reto teníamos que incorporar sonidos a diferentes acciones del videojuego.

¿Qué hemos cambiado?

En main.py hemos inicializado el sistema de sonido mediante pygame.mixer.init().

Hemos cargado los archivos de audio utilizando pygame.mixer.Sound().

Hemos añadido un sonido cuando el jugador dispara.

Hemos añadido un sonido cuando se destruyen meteoritos o enemigos.

Hemos incorporado un sonido cuando el jugador recibe daño.

Resultado: el videojuego cuenta con efectos de sonido que acompañan a las acciones principales.

Reto 4. Meteoritos giratorios y colisiones precisas

Para este reto teníamos que conseguir que los meteoritos girasen y mejorar la precisión de las colisiones.

¿Qué hemos cambiado?

En obstacle.py hemos implementado la rotación de los meteoritos.

Hemos utilizado las transformaciones de imágenes de Pygame para modificar su orientación.

Hemos incorporado máscaras de colisión mediante pygame.mask.

Hemos actualizado la máscara después de cada rotación para que coincida con la nueva imagen.

En main.py hemos utilizado mask.overlap() para comprobar las colisiones entre los meteoritos y los jugadores.

Resultado: los meteoritos giran durante la partida y las colisiones se detectan teniendo en cuenta los píxeles de las imágenes, en lugar de depender únicamente de sus rectángulos.

Reto 5. División de meteoritos

Para este reto teníamos que conseguir que los meteoritos se dividiesen en fragmentos al recibir un disparo.

¿Qué hemos cambiado?

En obstacle.py hemos creado el método split().

Hemos programado la generación de dos meteoritos más pequeños a partir del original.

Hemos calculado el tamaño de los fragmentos proporcionalmente al meteorito inicial.

Hemos añadido una condición para evitar que los meteoritos más pequeños sigan dividiéndose indefinidamente.

En main.py hemos añadido los fragmentos generados a la lista de obstáculos.

Resultado: cuando disparamos a un meteorito, este desaparece y se divide en dos fragmentos más pequeños, que continúan apareciendo en pantalla.

Reto 6. Naves enemigas que disparan

Para este reto teníamos que incorporar naves enemigas capaces de moverse y disparar contra los jugadores.

¿Qué hemos cambiado?

Hemos creado el archivo enemy.py, donde hemos implementado la clase Enemy.

Hemos programado la aparición de naves enemigas en la parte superior de la pantalla.

Hemos añadido movimiento horizontal y un sistema para cambiar de dirección al alcanzar los límites de la ventana.

Hemos creado el archivo enemy_bullet.py con la clase EnemyBullet para gestionar los proyectiles enemigos.

Hemos añadido un temporizador para que cada nave dispare aproximadamente cada 1,8 segundos.

En main.py hemos añadido una lista para almacenar los proyectiles enemigos.

Hemos implementado el movimiento y la eliminación de los proyectiles cuando salen de la pantalla.

Hemos añadido las colisiones entre los proyectiles enemigos y los jugadores.

Cuando un proyectil alcanza a un jugador, se comprueba si recibe daño y, en ese caso, se reproduce el sonido correspondiente.

También hemos permitido que el jugador destruya las naves enemigas con sus propios disparos, obteniendo 10 puntos adicionales.

Resultado: las naves enemigas aparecen, se desplazan, disparan contra los jugadores y pueden ser destruidas.

Reto 7. Fondo en movimiento

Para este reto teníamos que conseguir que el fondo se desplazase continuamente para dar sensación de movimiento.

¿Qué hemos cambiado?

En main.py hemos creado una variable para controlar la posición vertical del fondo.

Hemos establecido una velocidad de desplazamiento mediante BACKGROUND_SPEED.

Hemos utilizado el tiempo transcurrido entre fotogramas (dt) para controlar el movimiento.

Hemos dibujado dos copias de la imagen del fondo en posiciones diferentes.

Cuando una de las imágenes sale de la pantalla, vuelve a colocarse para mantener el desplazamiento continuo.

Hemos integrado el movimiento dentro del bucle de actualización de la partida, por lo que se detiene cuando el juego está pausado.

Resultado: el fondo se desplaza verticalmente de manera continua, dando la sensación de que la nave avanza por el espacio.