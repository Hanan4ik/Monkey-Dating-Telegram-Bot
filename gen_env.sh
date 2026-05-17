#!/bin/bash
if [[ -e .env ]] then
    rm .env
fi

touch .env
echo "Enter Mistral API KEY: "
read MISTRAL_API_KEY
echo "MISTRAL_API_KEY=$MISTRAL_API_KEY" >> .env

echo "Enter Agent ID: "
read AGENT_ID
echo "AGENT_ID=$AGENT_ID" >> .env

echo "Enter Agent Version: "
read AGENT_VERSION
echo "AGENT_VERSION=$AGENT_VERSION" >> .env

echo "Enter Bot Token: "
read BOT_TOKEN
echo "AGENT_VERSION=$BOT_TOKEN" >> .env
