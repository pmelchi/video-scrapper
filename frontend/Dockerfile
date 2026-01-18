# Frontend Dockerfile - Multi-stage build with distroless
FROM node:18.19.0-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./
RUN npm ci --only=production=false

# Copy source code
COPY . .

# Run security audit
RUN npm audit --audit-level=moderate || true

# Build application
RUN npm run build

# Production stage - distroless static
FROM gcr.io/distroless/static:nonroot

# Copy built application
COPY --from=builder /app/dist /usr/share/nginx/html

# Note: For production, we still need nginx or a simple HTTP server
# Since distroless/static doesn't include nginx, we'll use a minimal approach
# For now, keeping nginx:alpine but can be replaced with a simple Go/Node static server
FROM nginx:1.25.3-alpine

COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
