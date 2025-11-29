FROM apache/airflow:2.11.0-python3.12

ENV AIRFLOW_VERSION="2.11.0" \
     PYTHON_VERSION="3.12"

ENV CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"

RUN pip install --no-cache-dir --constraint "${CONSTRAINT_URL}" \
                           apache-airflow-providers-papermill \
                           apache-airflow-providers-slack \
                           apache-airflow-providers-amazon \
                           apache-airflow-providers-google \
                           apache-airflow-providers-apache-kafka \
                           "apache-airflow[kubernetes]==${AIRFLOW_VERSION}" \
                           kubernetes \
                           gspread \
                           google \
                           google-cloud-bigquery \
                           cloudpickle \
                           papermill \
                           nbconvert \
                           ipykernel \
                           jupyter   \
                           apache-airflow-providers-papermill

USER root
RUN apt-get update \
   && apt-get install -y --no-install-recommends \
         vim \
   && apt-get autoremove -yqq --purge \
   && apt-get clean \
   && rm -rf /var/lib/apt/lists/*
USER airflow
