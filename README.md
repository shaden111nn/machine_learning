# Task 4: Model Deployment

    docker build -t cars-api .
    docker run -d -p 5000:5000 --name cars-container cars-api
    docker exec cars-container python test_api.py
    docker logs cars-container

Stop and remove: `docker rm -f cars-container`
