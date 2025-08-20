#!/bin/bash


GITLAB_URL="http://192.168.88.235:8080"
ACCESS_TOKEN=""


declare -a USERS=(
  '{"email":"user11@example.com","password":"pass123@","username":"user11","name":"User 11"}'
  '{"email":"user12@example.com","password":"pass123@","username":"user12","name":"User 12"}'
  '{"email":"user13@example.com","password":"pass123@","username":"user13","name":"User 13"}'
)


for user in "${USERS[@]}"; do
  response=$(curl --silent --show-error --fail \
    --request POST \
    --header "PRIVATE-TOKEN: $ACCESS_TOKEN" \
    --header "Content-Type: application/json" \
    --data "$user" \
    "$GITLAB_URL/api/v4/users")
  
  echo "Created user: $response"
done