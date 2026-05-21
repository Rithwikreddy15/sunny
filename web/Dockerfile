# syntax=docker/dockerfile:1

# Use Node.js image
FROM node:24-alpine

# Set working directory
WORKDIR /usr/src/app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install --legacy-peer-deps

# Copy all project files
COPY . .

# Build Angular application
RUN npm run build

# Install http-server globally
RUN npm install -g http-server

# Expose Angular production port
EXPOSE 4200

# Start Angular application
CMD ["http-server", "dist/web/browser", "-p", "4200", "-a", "0.0.0.0"]