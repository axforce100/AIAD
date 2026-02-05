FROM nginx:alpine

# Copy static frontend files
COPY public/ /usr/share/nginx/html/

# Replace default nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf