FROM ubuntu:24.04
WORKDIR /usr/src/app
RUN apt-get update && apt-get install -y curl ca-certificates
RUN curl -fsSL https://deb.nodesource.com/setup_16.x | bash -
RUN apt-get install -y nodejs
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
RUN npm install -g serve@14.2.4
EXPOSE 5001
CMD ["serve", "-s", "-l", "5001", "build"]
