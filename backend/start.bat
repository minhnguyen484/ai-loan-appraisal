#!/bin/bash
export PYTHONPATH=.
mkdir -p ${UPLOAD_DIR:-/app/uploads}
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
