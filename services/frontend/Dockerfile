FROM nginx:alpine

# Copy static frontend files
COPY services/frontend/public/ /usr/share/nginx/html/

# Replace default nginx config
COPY services/frontend/nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80