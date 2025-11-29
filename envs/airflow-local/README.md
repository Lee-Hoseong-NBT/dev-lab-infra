# Airflow Local Development DAG Mount & Secret Setup Guide

This README describes how to configure Airflow in a local development environment
to mount a host DAG directory into Airflow pods and how to add the required Airflow secrets.

The local DAG directory will be referred to as **`Local_Dag_Directory`**  
(e.g., `/Users/.../dags` on your machine).

---

# 1. Added Template Files

## 1.1. [`templates/local-airflow-dags-pv.yaml`](../../helm/airflow/templates/local-airflow-dags-pv.yaml)

Defines a **PersistentVolume (PV)** using a static `hostPath` that points to the Minikube node path
where your local DAG directory will be mounted.

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: airflow-dags-pv
spec:
  capacity:
    storage: 1Gi
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: ""
  hostPath:
    path: /mnt/airflow/dags
```

---

## 1.2. [`templates/local-airflow-dags-pvc.yaml`](../../helm/airflow/templates/local-airflow-dags-pvc.yaml)

Defines a PVC that binds directly to the above PV.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: airflow-dags-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
  storageClassName: ""
  volumeName: airflow-dags-pv
```

# 2. Mount Local Directory to Minikube Node

Before launching Airflow, mount your host DAG directory into Minikube:

```bash
minikube mount Local_Dag_Directory:/mnt/airflow/dags
```

- **Left side**: your local DAG folder  
- **Right side**: PV `hostPath.path` location inside the Minikube node  

⚠️ This command must remain running while Airflow is used.

---

# 3. Verification

```bash
kubectl exec -it <airflow-web-or-scheduler-pod> -- ls /opt/airflow/dags
```

Your local DAG files should appear.

---

# 4. Summary Table

| Component | Purpose |
|----------|---------|
| PV | Exposes `/mnt/airflow/dags` on Minikube |
| PVC | Claims the PV for Airflow |
| values.yaml | Mounts PVC into `/opt/airflow/dags` |
| minikube mount | Connects `Local_Dag_Directory` to Minikube |

---

# 5. Airflow Required Secrets

Local Airflow requires two secrets:

- `airflow-fernet-key` — encrypts Connections & Variables  
- `airflow-webserver-secret-key` — secures Airflow Webserver sessions  

Both must be created manually or managed via Helm.

---

## 5.1 Fernet Key Secret (`airflow-fernet-key`)

### Generate Fernet Key

```bash
openssl rand -base64 32
```

### Template: [`templates/local-airflow-fernet-key-secret.yaml`](../../helm/airflow/templates/local-airflow-fernet-key-secret.yaml)

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: airflow-fernet-key
type: Opaque
stringData:
  fernet-key: "YOUR_FERNET_KEY_HERE"
```

---

## 5.2 Webserver Secret Key (`airflow-webserver-secret-key`)

### Generate Secret Key

```bash
openssl rand -hex 32
```

### Template: [`templates/local-airflow-webserver-secret-key.yaml`](../../helm/airflow/templates/local-airflow-webserver-secret-key.yaml)

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: airflow-webserver-secret-key
type: Opaque
stringData:
  webserver-secret-key: "YOUR_WEBSERVER_SECRET_KEY_HERE"
```

---

## 5.3 values.yaml Reference

```yaml
fernetKeySecretName: airflow-fernet-key
webserverSecretKeySecretName: airflow-webserver-secret-key
```

---

# 6. Final Workflow

1. Prepare your `Local_Dag_Directory`
2. Run:

```bash
minikube mount Local_Dag_Directory:/mnt/airflow/dags
```

3. Deploy Airflow Helm chart
4. Add both secrets
5. Confirm DAG sync in Airflow

---

This setup enables **true local development** with instant DAG synchronization and correct Airflow security configuration.
