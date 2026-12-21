# Imagen para S2, S3 y S4: PHP-FPM con la extensión mysqli, que extagram.php y upload.php necesitan.
FROM php:fpm
RUN docker-php-ext-install mysqli
# Carpeta de subidas (S4): el volumen "uploads" hereda este propietario en el primer arranque
RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads
