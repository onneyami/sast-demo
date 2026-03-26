#!/bin/bash
cd sonarqube
docker-compose up -d
echo "Waiting for SonarQube to start..."
sleep 60
echo "SonarQube running at http://localhost:9000"
echo "Default credentials: admin/admin"