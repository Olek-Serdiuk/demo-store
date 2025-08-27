#!/bin/bash

# Prompt user to enter their username, password and client secret


# Run locust container with specified environment variables and mount current directory as volume
sudo docker run --rm -p 8089:8089 \
-v $PWD:/mnt/locust \
locustio/locust \
-f /mnt/locust/locustfile.py --host=$1
