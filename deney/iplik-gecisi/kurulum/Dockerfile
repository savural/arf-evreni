FROM python:3.13-slim
RUN pip install --no-cache-dir numpy==2.5.3 && mkdir -p /is/veri && chown 10001:10001 /is/veri
WORKDIR /is
COPY isci.py cekirdek.py HIPOTEZ.md DONDURMA.sha256 ./
USER 10001:10001
ENV PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ENTRYPOINT ["python", "isci.py"]
