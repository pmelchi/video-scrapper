# Frontend Dockerfile - Multi-stage build
FROM node:24.13.0-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./
RUN npm install

# Copy source code
COPY . .

# Run security audit
RUN npm audit --audit-level=moderate || true

# Build application
RUN npm run build

# Production stage - nginx
FROM nginx:1.29.4-alpine

# Copy built application
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
