# Build and publish application to Docker Hub

```
./build_and_publish.sh <version>
```

version parameter is optional, if not provided image will be build and tagged with latest tag only

# Deploy on Kubernetes cluster
```
k apply -f manifests/deployment.yaml
```