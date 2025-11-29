# 이미지 빌드
build-airflow:
	minikube image build -t local/airflow-custom:dev docker/airflow

build-embulk:
	minikube image build -t local/embulk-custom:dev docker/embulk
