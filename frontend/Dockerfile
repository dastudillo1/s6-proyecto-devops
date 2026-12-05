# Imagen oficial de Nginx, versión liviana y con etiqueta específica.
FROM nginx:1.27-alpine

# Reemplaza la configuración por defecto por la nuestra (proxy hacia "api").
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copia la página estática del catálogo.
COPY src/ /usr/share/nginx/html/

EXPOSE 80