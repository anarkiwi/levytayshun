ARG PYTHON_VERSION=3.12

FROM python:${PYTHON_VERSION}-slim-trixie AS system
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl gnupg gcc libc6-dev git \
    && curl -fsSL https://apt.llvm.org/llvm-snapshot.gpg.key \
        | gpg --dearmor -o /usr/share/keyrings/llvm.gpg \
    && echo "deb [signed-by=/usr/share/keyrings/llvm.gpg] https://apt.llvm.org/trixie/ llvm-toolchain-trixie-22 main" \
        > /etc/apt/sources.list.d/llvm.list \
    && apt-get update && apt-get install -y --no-install-recommends \
        llvm-22 mlir-22-tools clang-format-22 \
    && ln -s /usr/lib/llvm-22/bin/clang-format /usr/local/bin/clang-format \
    && rm -rf /var/lib/apt/lists/*
ENV PATH=/usr/lib/llvm-22/bin:$PATH

FROM system AS pydeps
WORKDIR /src
COPY pyproject.toml .
RUN python -c "import tomllib; p = tomllib.load(open('pyproject.toml', 'rb'))['project']; \
print('\n'.join(p['dependencies'] + p['optional-dependencies']['dev']))" > /requirements.txt \
    && pip install --no-cache-dir -r /requirements.txt

FROM python:${PYTHON_VERSION}-slim-trixie AS wheelcheck
COPY . /src
RUN pip install --no-cache-dir /src tqdm \
    && cd /src/tools && python -I import_all.py

FROM pydeps AS test
ENV OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
COPY . .
RUN pip install --no-cache-dir --no-deps -e .
CMD ["docker/check.sh"]
