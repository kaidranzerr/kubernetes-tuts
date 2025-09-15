
# minikube start --driver=docker
# minikube status
# kubectl get all -A
# info about the pods --> kubectl get pods -A
# pods are runnign kubernetes internal services on top of docker services 
# minikube stop --> minikube delete --all

# for a node --> kubectl get nodes -A
# if we want that the moment clusters are formed we have multiple nodes
# minikube start --nodes==2


# Images
# Blueprint: An image is like a recipe or template that contains everything needed to run an application, including the code, libraries, and settings.

# Read-only: Images cannot be changed once created; they are used to make containers, which are the running versions of these images.

# Reusable: Images can be saved, shared, and used on any system to create multiple containers, ensuring consistency everywhere

# adding image to minikube cluster
# minikube image load kubernetes-test-app:latest

# in any deployment file use 3 hypens --> --- for making a service file in the same file

# to apply deployment file --> kubectl apply -f deployment.yaml
# kubectl delete deployment kubernetes-test-app 

# kubectl get pods -A
# kubectl get nodes -A

# deleting individual pods
# kubectl delete pod <name/id>


# service file will give us single endpoint where we will be able to use our service deployed in a kubernetes cluster
# minikube service kubernetes-test-app
# minikube dashboard

# kubectl get endpoints
# kubectl get services


# load balancing
# kubectl get pods
# kubectl logs -f <name/id>