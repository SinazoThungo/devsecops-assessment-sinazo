
# ==========================================
# Stage 1: Backend Build
# ==========================================
FROM maven:3.9-eclipse-temurin-17 AS backend-build

WORKDIR /build

# Download Maven dependencies
COPY country-service-main/pom.xml .
RUN mvn -B dependency:go-offline

# Copy backend source code
COPY country-service-main/src/ ./src/

# Compile and package the application
RUN mvn -B clean package \
    -DskipTests \
    -Dcheckstyle.skip=true


# ==========================================
# Stage 2: Backend Runtime
# ==========================================
FROM gcr.io/distroless/java17-debian13:nonroot AS backend

WORKDIR /app

# Copy only the packaged application
COPY --from=backend-build --chown=0:0 --chmod=0444 \
    /build/target/country-service-0.0.1-SNAPSHOT.jar \
    /app/app.jar

# Enforce non-root execution
USER 65532:65532

EXPOSE 8081

ENTRYPOINT ["java", "-jar", "/app/app.jar"]


# ==========================================
# Stage 3: Frontend Build
# ==========================================
FROM node:22-bookworm-slim AS frontend-build

WORKDIR /build

# Install dependencies from the lock file
COPY country-flags-app-main/package.json \
     country-flags-app-main/package-lock.json ./

RUN npm ci

# Copy frontend source code
COPY country-flags-app-main/public/ ./public/
COPY country-flags-app-main/src/ ./src/

ENV REACT_APP_API_URL=http://localhost:8081
ENV GENERATE_SOURCEMAP=false

# Generate production build
RUN npm run build

# Install lightweight runtime web server
RUN npm install --prefix /runtime --omit=dev --save-exact serve@14.2.4


# ==========================================
# Stage 4: Frontend Runtime
# ==========================================
FROM node:22-alpine AS frontend

WORKDIR /app

# Copy compiled frontend
COPY --from=frontend-build --chown=0:0 \
    /build/build/ ./build/

# Copy web server dependencies
COPY --from=frontend-build --chown=0:0 \
    /runtime/node_modules/ ./node_modules/

# Enforce non-root execution
USER 65532:65532

EXPOSE 8080

ENTRYPOINT ["node"]

CMD ["/app/node_modules/serve/build/main.js", \
     "-s", "/app/build", "-l", "8080"]


