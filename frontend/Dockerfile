FROM node:22-alpine3.22

WORKDIR /app/

COPY package.json ./
COPY server.js ./
COPY public/ ./public/

RUN npm install

CMD ["npm", "start"]