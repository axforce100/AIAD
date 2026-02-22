#!/bin/bash

echo "======================================"
echo " AI Microservices Deployment Script"
echo "======================================"

# --------------------------------------
# STEP 0 – Enable Required Addons
# --------------------------------------
echo "Enabling Minikube addons..."
minikube addons enable ingress
minikube addons enable metrics-server

# --------------------------------------
# STEP 1 – Build & Push Docker Images
# --------------------------------------
echo "Building and pushing Docker images..."

docker build -t axforce100/ai-inference:latest -f services/ai-inference/Dockerfile .
docker push axforce100/ai-inference:latest

docker build -t axforce100/api-gateway:latest -f services/api-gateway/Dockerfile .
docker push axforce100/api-gateway:latest

docker build -t axforce100/frontend:latest -f services/frontend/Dockerfile .
docker push axforce100/frontend:latest

docker build -t axforce100/model-development:latest -f services/model-development/Dockerfile .
docker push axforce100/model-development:latest

docker build -t axforce100/data-service:latest -f services/data-service/Dockerfile services/data-service
docker push axforce100/data-service:latest

docker build -t axforce100/dashboard-service:latest -f services/dashboard-service/Dockerfile services/dashboard-service
docker push axforce100/dashboard-service:latest

echo "Docker images built and pushed."

# --------------------------------------
# STEP 2 – Deploy Storage Layer
# --------------------------------------
echo "Deploying StorageClass and PVCs..."

kubectl apply -f k8s/storageclass.yaml
kubectl apply -f k8s/model-pvc.yaml
kubectl apply -f k8s/mysql-pvc.yaml

# --------------------------------------
# STEP 3 – Deploy Secrets & Conffigmap
# --------------------------------------
echo "Deploying Secrets/ConfigMap..."
kubectl apply -f k8s/mysql-secret.yaml
kubectl apply -f k8s/api-config-map.yaml


# --------------------------------------
# STEP 4 – Deploy Database
# --------------------------------------
echo "Deploying MySQL..."
kubectl apply -f k8s/mysql-deploy.yaml
kubectl apply -f k8s/mysql-service.yaml

echo "Waiting for MySQL to be ready..."
kubectl rollout status deployment/mysql

# --------------------------------------
# STEP 5 – Run Model Training Job
# --------------------------------------
echo "Running model training job..."
kubectl apply -f k8s/model-job.yaml

# --------------------------------------
# STEP 6 – Deploy Application Services
# --------------------------------------
echo "Deploying AI Inference..."
kubectl apply -f k8s/ai-inference-deploy.yaml
kubectl apply -f k8s/ai-inference-service.yaml

echo "Deploying API Gateway..."
kubectl apply -f k8s/api-deploy.yaml
kubectl apply -f k8s/api-service.yaml

echo "Deploying Data Service..."
kubectl apply -f k8s/data-service-deploy.yaml
kubectl apply -f k8s/data-service.yaml

echo "Deploying Frontend..."
kubectl apply -f k8s/frontend-deploy.yaml
kubectl apply -f k8s/frontend-service.yaml

echo "Deploying Dashboard..."
kubectl apply -f k8s/dashboard-deploy.yaml
kubectl apply -f k8s/dashboard-service.yaml


# --------------------------------------
# STEP 7 – Deploy Horizontal Pod Autoscaler
# --------------------------------------
echo "Deploying HPA..."
kubectl apply -f k8s/ai-inference-hpa.yaml
kubectl apply -f k8s/api-hpa.yaml

# --------------------------------------
# STEP 8 – Deploy Ingress
# --------------------------------------
echo "Deploying Ingress..."
kubectl apply -f k8s/ingress.yaml

# --------------------------------------
# FINAL STATUS
# --------------------------------------
echo "======================================"
echo "Deployment Summary"
echo "======================================"

kubectl get pods
kubectl get svc
kubectl get hpa
kubectl get ingress

echo "======================================"
echo "Deployment Complete"
echo "======================================"